# Devirtualized pseudocode — chain bdll_1803bd4f3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bd4f3` |
| seed | `0xa4fdf21855d23fcd` |
| insns_emulated | `4000` |
| expected_insns | `1611` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dcc94` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2469 |
| raw mem_writes | 4832 |
| stmts after lifting | 4891 |
| constant-only writes before fold | 3480 |
| constant-only writes after fold  | 3480 |
| byte-stores coalesced | 256 |
| stmts killed by DCE | 2535 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.66 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dcc96
```

## CSE common sub-expressions

```
    t1 = (v9288 - v9290)
    t2 = (v9384 + v9290)
    t3 = (v9446 - v9438)
    t4 = (v9456 + v9448)
    t5 = (v9481 - v9468)
    t6 = (v9497 + v9489)
    t7 = (v9458 - v9468)
    t8 = (v9468 + v9438)
    t9 = (v9543 + v9535)
   t10 = concat(extract<63:8>(v9388), 0x0)
   t11 = (v11035 + v10992)
   t12 = (v11977 - v11970)
   t13 = (v11987 + v11979)
   t14 = (v11999 + v12007)
   t15 = (v15132 + v12095)
   t16 = (v15146 - v15144)
   t17 = -(v15144)
   t18 = (v15171 - v15167)
   t19 = (v15189 + v15167)
   t20 = (v15144 + v15193)
   t21 = (v15148 - v15193)
   t22 = -(v15193)
   t23 = (v15245 + v15229)
   t24 = (v15272 - v15279)
   t25 = (v15289 + v15281)
   t26 = (v15279 + v15299)
   t27 = (v15305 - v15312)
   t28 = (v15328 + v15320)
   t29 = (v15299 + v15338)
   t30 = -(v15342)
   t31 = (v15364 - v15312)
   t32 = (v15371 - v15338)
   t33 = (v15395 + v15387)
   t34 = (v15338 + v15312)
   t35 = (v15413 + v15421)
   t36 = (v15447 + v15443)
   t37 = (v15466 - v15481)
   t38 = (v15493 + v15485)
   t39 = (v15437 + v15481)
   t40 = (v15449 - v15481)
   t41 = (v15503 + v15519)
   t42 = (v15511 - v15519)
   t43 = (v15566 + v15523)
   t44 = concat(extract<63:8>(v15531), 0x0)
   t45 = concat(extract<63:8>(v15725), 0x1)
   t46 = concat(extract<63:8>(v15725), 0x0)
   t47 = (v16438 * v16436)
   t48 = (v16444 >> 0x20)
   t49 = (v16453 >> 0x3c)
   t50 = (v16446 >> (zext<64>(extract<7:0>(v16455)) & 0x3f))
   t51 = (v16462 ^ v16440)
   t52 = (v16469 * v16436)
   t53 = (v16476 ^ v16434)
   t54 = (v16487 * v16480)
   t55 = -(v16489)
   t56 = (v16505 * v16480)
   t57 = -(v16507)
   t58 = (v16523 * v16480)
   t59 = -(v16525)
   t60 = (v16541 * v16480)
   t61 = -(v16543)
   t62 = (v16559 * v16480)
   t63 = (v16565 ^ v16434)
   t64 = (v16567 ^ v16561)
   t65 = (v16581 * v16480)
   t66 = (v16587 - v16583)
   t67 = extract<63:56>(v2059)
   t68 = extract<55:48>(v2059)
   t69 = extract<47:40>(v2059)
   t70 = extract<39:32>(v2059)
   t71 = extract<31:24>(v2059)
   t72 = extract<23:16>(v2059)
   t73 = extract<15:8>(v2059)
   t74 = extract<63:56>(v2050)
   t75 = extract<55:48>(v2050)
   t76 = extract<47:40>(v2050)
   t77 = extract<39:32>(v2050)
   t78 = extract<31:24>(v2050)
   t79 = extract<23:16>(v2050)
   t80 = extract<15:8>(v2050)
   t81 = extract<63:56>(v2056)
   t82 = extract<55:48>(v2056)
   t83 = extract<47:40>(v2056)
   t84 = extract<39:32>(v2056)
   t85 = extract<31:24>(v2056)
   t86 = extract<23:16>(v2056)
   t87 = extract<15:8>(v2056)
   t88 = extract<63:56>(v2048)
   t89 = extract<55:48>(v2048)
   t90 = extract<47:40>(v2048)
   t91 = extract<39:32>(v2048)
   t92 = extract<31:24>(v2048)
   t93 = extract<23:16>(v2048)
   t94 = extract<15:8>(v2048)
   t95 = extract<63:56>(v2049)
   t96 = extract<55:48>(v2049)
   t97 = extract<47:40>(v2049)
   t98 = extract<39:32>(v2049)
   t99 = extract<31:24>(v2049)
  t100 = extract<23:16>(v2049)
  t101 = extract<15:8>(v2049)
  t102 = extract<63:56>(v2055)
  t103 = extract<55:48>(v2055)
  t104 = extract<47:40>(v2055)
  t105 = extract<39:32>(v2055)
  t106 = extract<31:24>(v2055)
  t107 = extract<23:16>(v2055)
  t108 = extract<15:8>(v2055)
  t109 = extract<63:56>(v2054)
  t110 = extract<55:48>(v2054)
  t111 = extract<47:40>(v2054)
  t112 = extract<39:32>(v2054)
  t113 = extract<31:24>(v2054)
  t114 = extract<23:16>(v2054)
  t115 = extract<15:8>(v2054)
  t116 = extract<63:56>(v2051)
  t117 = extract<55:48>(v2051)
  t118 = extract<47:40>(v2051)
  t119 = extract<39:32>(v2051)
  t120 = extract<31:24>(v2051)
  t121 = extract<23:16>(v2051)
  t122 = extract<15:8>(v2051)
  t123 = extract<63:56>(v2247)
  t124 = extract<55:48>(v2247)
  t125 = extract<47:40>(v2247)
  t126 = extract<39:32>(v2247)
  t127 = extract<31:24>(v2247)
  t128 = extract<23:16>(v2247)
  t129 = extract<15:8>(v2247)
  t130 = extract<63:56>(v2058)
  t131 = extract<55:48>(v2058)
  t132 = extract<47:40>(v2058)
  t133 = extract<39:32>(v2058)
  t134 = extract<31:24>(v2058)
  t135 = extract<23:16>(v2058)
  t136 = extract<15:8>(v2058)
  t137 = extract<63:56>(v2053)
  t138 = extract<55:48>(v2053)
  t139 = extract<47:40>(v2053)
  t140 = extract<39:32>(v2053)
  t141 = extract<31:24>(v2053)
  t142 = extract<23:16>(v2053)
  t143 = extract<15:8>(v2053)
  t144 = extract<63:56>(v2057)
  t145 = extract<55:48>(v2057)
  t146 = extract<47:40>(v2057)
  t147 = extract<39:32>(v2057)
  t148 = extract<31:24>(v2057)
  t149 = extract<23:16>(v2057)
  t150 = extract<15:8>(v2057)
  t151 = extract<63:56>(v6812)
  t152 = extract<55:48>(v6812)
  t153 = extract<47:40>(v6812)
  t154 = extract<39:32>(v6812)
  t155 = extract<31:24>(v6812)
  t156 = extract<23:16>(v6812)
  t157 = extract<15:8>(v6812)
  t158 = extract<63:56>(v6825)
  t159 = extract<55:48>(v6825)
  t160 = extract<47:40>(v6825)
  t161 = extract<39:32>(v6825)
  t162 = extract<31:24>(v6825)
  t163 = extract<23:16>(v6825)
  t164 = extract<15:8>(v6825)
  t165 = extract<63:56>(v6838)
  t166 = extract<55:48>(v6838)
  t167 = extract<47:40>(v6838)
  t168 = extract<39:32>(v6838)
  t169 = extract<31:24>(v6838)
  t170 = extract<23:16>(v6838)
  t171 = extract<15:8>(v6838)
  t172 = extract<63:56>(v6851)
  t173 = extract<55:48>(v6851)
  t174 = extract<47:40>(v6851)
  t175 = extract<39:32>(v6851)
  t176 = extract<31:24>(v6851)
  t177 = extract<23:16>(v6851)
  t178 = extract<15:8>(v6851)
  t179 = extract<63:56>(v6916)
  t180 = extract<55:48>(v6916)
  t181 = extract<47:40>(v6916)
  t182 = extract<39:32>(v6916)
  t183 = extract<31:24>(v6916)
  t184 = extract<23:16>(v6916)
  t185 = extract<15:8>(v6916)
  t186 = extract<63:56>(v9388)
  t187 = extract<55:48>(v9388)
  t188 = extract<47:40>(v9388)
  t189 = extract<39:32>(v9388)
  t190 = extract<31:24>(v9388)
  t191 = extract<23:16>(v9388)
  t192 = extract<15:8>(v9388)
  t193 = extract<63:56>(v9557)
  t194 = extract<55:48>(v9557)
  t195 = extract<47:40>(v9557)
  t196 = extract<39:32>(v9557)
  t197 = extract<31:24>(v9557)
  t198 = extract<23:16>(v9557)
  t199 = extract<15:8>(v9557)
  t200 = extract<63:56>(v10827)
  t201 = extract<55:48>(v10827)
  t202 = extract<47:40>(v10827)
  t203 = extract<39:32>(v10827)
  t204 = extract<31:24>(v10827)
  t205 = extract<23:16>(v10827)
  t206 = extract<15:8>(v10827)
  t207 = extract<63:56>(v11037)
  t208 = extract<55:48>(v11037)
  t209 = extract<47:40>(v11037)
  t210 = extract<39:32>(v11037)
  t211 = extract<31:24>(v11037)
  t212 = extract<23:16>(v11037)
  t213 = extract<15:8>(v11037)
  t214 = extract<63:56>(v11137)
  t215 = extract<55:48>(v11137)
  t216 = extract<47:40>(v11137)
  t217 = extract<39:32>(v11137)
  t218 = extract<31:24>(v11137)
  t219 = extract<23:16>(v11137)
  t220 = extract<15:8>(v11137)
  t221 = extract<63:56>(v11150)
  t222 = extract<55:48>(v11150)
  t223 = extract<47:40>(v11150)
  t224 = extract<39:32>(v11150)
  t225 = extract<31:24>(v11150)
  t226 = extract<23:16>(v11150)
  t227 = extract<15:8>(v11150)
  t228 = extract<63:56>(v11163)
  t229 = extract<55:48>(v11163)
  t230 = extract<47:40>(v11163)
  t231 = extract<39:32>(v11163)
  t232 = extract<31:24>(v11163)
  t233 = extract<23:16>(v11163)
  t234 = extract<15:8>(v11163)
  t235 = extract<63:56>(v11189)
  t236 = extract<55:48>(v11189)
  t237 = extract<47:40>(v11189)
  t238 = extract<39:32>(v11189)
  t239 = extract<31:24>(v11189)
  t240 = extract<23:16>(v11189)
  t241 = extract<15:8>(v11189)
  t242 = extract<63:56>(v11202)
  t243 = extract<55:48>(v11202)
  t244 = extract<47:40>(v11202)
  t245 = extract<39:32>(v11202)
  t246 = extract<31:24>(v11202)
  t247 = extract<23:16>(v11202)
  t248 = extract<15:8>(v11202)
  t249 = extract<63:56>(v12013)
  t250 = extract<55:48>(v12013)
  t251 = extract<47:40>(v12013)
  t252 = extract<39:32>(v12013)
  t253 = extract<31:24>(v12013)
  t254 = extract<23:16>(v12013)
  t255 = extract<15:8>(v12013)
  t256 = extract<63:56>(v15249)
  t257 = extract<55:48>(v15249)
  t258 = extract<47:40>(v15249)
  t259 = extract<39:32>(v15249)
  t260 = extract<31:24>(v15249)
  t261 = extract<23:16>(v15249)
  t262 = extract<15:8>(v15249)
  t263 = extract<63:56>(v15136)
  t264 = extract<55:48>(v15136)
  t265 = extract<47:40>(v15136)
  t266 = extract<39:32>(v15136)
  t267 = extract<31:24>(v15136)
  t268 = extract<23:16>(v15136)
  t269 = extract<15:8>(v15136)
  t270 = extract<63:56>(v15725)
  t271 = extract<55:48>(v15725)
  t272 = extract<47:40>(v15725)
  t273 = extract<39:32>(v15725)
  t274 = extract<31:24>(v15725)
  t275 = extract<23:16>(v15725)
  t276 = extract<15:8>(v15725)
  t277 = extract<63:56>(v15425)
  t278 = extract<55:48>(v15425)
  t279 = extract<47:40>(v15425)
  t280 = extract<39:32>(v15425)
  t281 = extract<31:24>(v15425)
  t282 = extract<23:16>(v15425)
  t283 = extract<15:8>(v15425)
  t284 = extract<63:56>(v15570)
  t285 = extract<55:48>(v15570)
  t286 = extract<47:40>(v15570)
  t287 = extract<39:32>(v15570)
  t288 = extract<31:24>(v15570)
  t289 = extract<23:16>(v15570)
  t290 = extract<15:8>(v15570)
  t291 = extract<63:56>(v16296)
  t292 = extract<55:48>(v16296)
  t293 = extract<47:40>(v16296)
  t294 = extract<39:32>(v16296)
  t295 = extract<31:24>(v16296)
  t296 = extract<23:16>(v16296)
  t297 = extract<15:8>(v16296)
  t298 = extract<63:56>(v16316)
  t299 = extract<55:48>(v16316)
  t300 = extract<47:40>(v16316)
  t301 = extract<39:32>(v16316)
  t302 = extract<31:24>(v16316)
  t303 = extract<23:16>(v16316)
  t304 = extract<15:8>(v16316)
  t305 = extract<63:56>(v16274)
  t306 = extract<55:48>(v16274)
  t307 = extract<47:40>(v16274)
  t308 = extract<39:32>(v16274)
  t309 = extract<31:24>(v16274)
  t310 = extract<23:16>(v16274)
  t311 = extract<15:8>(v16274)
  t312 = extract<63:56>(v16308)
  t313 = extract<55:48>(v16308)
  t314 = extract<47:40>(v16308)
  t315 = extract<39:32>(v16308)
  t316 = extract<31:24>(v16308)
  t317 = extract<23:16>(v16308)
  t318 = extract<15:8>(v16308)
  t319 = extract<7:0>(v16583)
  t320 = (0x2 * extract<7:0>(v16583))
  t321 = (0x3 * extract<7:0>(v16583))
  t322 = (0x4 * extract<7:0>(v16583))
  t323 = (0x5 * extract<7:0>(v16583))
  t324 = (0x6 * extract<7:0>(v16583))
  t325 = (0x7 * extract<7:0>(v16583))
  t326 = (0x8 * extract<7:0>(v16583))
  t327 = (0x9 * extract<7:0>(v16583))
  t328 = (0xa * extract<7:0>(v16583))
  t329 = (0xb * extract<7:0>(v16583))
  t330 = (0xc * extract<7:0>(v16583))
  t331 = (0xd * extract<7:0>(v16583))
  t332 = (0xe * extract<7:0>(v16583))
  t333 = (0xf * extract<7:0>(v16583))
  t334 = (0x10 * extract<7:0>(v16583))
  t335 = (0x11 * extract<7:0>(v16583))
  t336 = (0x12 * extract<7:0>(v16583))
  t337 = (0x13 * extract<7:0>(v16583))
  t338 = (0x14 * extract<7:0>(v16583))
  t339 = (0x15 * extract<7:0>(v16583))
  t340 = (0x16 * extract<7:0>(v16583))
  t341 = (0x17 * extract<7:0>(v16583))
  t342 = (0x18 * extract<7:0>(v16583))
  t343 = (0x19 * extract<7:0>(v16583))
  t344 = (0x1a * extract<7:0>(v16583))
  t345 = (0x1b * extract<7:0>(v16583))
  t346 = (0x1c * extract<7:0>(v16583))
  t347 = (0x1d * extract<7:0>(v16583))
  t348 = (0x1e * extract<7:0>(v16583))
  t349 = (0x1f * extract<7:0>(v16583))
  t350 = (0x20 * extract<7:0>(v16583))
  t351 = (0x21 * extract<7:0>(v16583))
  t352 = (0x22 * extract<7:0>(v16583))
  t353 = (0x23 * extract<7:0>(v16583))
  t354 = (0x24 * extract<7:0>(v16583))
  t355 = (0x25 * extract<7:0>(v16583))
  t356 = (0x26 * extract<7:0>(v16583))
  t357 = (0x27 * extract<7:0>(v16583))
  t358 = (0x28 * extract<7:0>(v16583))
  t359 = (0x29 * extract<7:0>(v16583))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180fbc5ba: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180707c63: mov rbp, rsp
    rbp = v2770;

    // 0x180707c6d: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180707c81: mov r8, r12
    r8 = v2673;

    // 0x180707c94: mov rdi, rax
    rdi = v2792;

    // 0x180707c97: mov rsi, rax
    rsi = v2792;

    // 0x180707cb7: mov rdi, rcx
    rdi = v2891;

    // 0x180707cbe: or rdx, rdi
    rdx = v2829;

    // 0x180707cc1: mov rdi, rsi
    rdi = v2838;

    // 0x180707cee: or rdx, rax
    rdx = v2964;

    // 0x180707cfb: mov rdi, rsi
    rdi = v2838;

    // 0x180707cfe: xor rdi, r9
    rdi = v2978;

    // 0x180707d05: mov rax, rdi
    rax = v2989;

    // 0x180707d0c: mov r14, qword ptr [r8 + 0x198]
    r14 = v2731;

    // 0x180707d1e: mov r8, rdi
    r8 = v2989;

    // 0x180707d39: mov r11, rsi
    r11 = v2838;

    // 0x180707d3c: xor r11, r10
    r11 = v3048;

    // 0x180707d43: mov rax, r11
    rax = v3059;

    // 0x180707d4a: mov rdi, r11
    rdi = v3059;

    // 0x180707d70: mov r10, rsi
    r10 = v2838;

    // 0x180707d73: xor r10, r9
    r10 = v3114;

    // 0x180707d7a: mov rax, r10
    rax = v3125;

    // 0x180707d81: mov r11, r10
    r11 = v3125;

    // 0x180707dcc: mov r9, rsi
    r9 = v2838;

    // 0x180707dcf: xor r9, r8
    r9 = v3214;

    // 0x180707dd6: mov rax, r9
    rax = v3225;

    // 0x180707ddd: mov r10, r9
    r10 = v3225;

    // 0x180707e18: mov rcx, rax
    rcx = v3308;

    // 0x180707e1b: mov r11, rax
    r11 = v3308;

    // 0x180707e25: add rcx, rdx
    rcx = v2971;

    // 0x180707e70: mov rcx, rsi
    rcx = v2838;

    // 0x180707e9a: or r15, rax
    r15 = v3425;

    // 0x180707e9f: mov rax, rsi
    rax = v2838;

    // 0x180707ec2: or r15, rax
    r15 = v3560;

    // 0x180707ecf: mov rdi, rsi
    rdi = v2838;

    // 0x180707ed2: xor rdi, rdx
    rdi = v3574;

    // 0x180707ed9: mov rax, rdi
    rax = v3585;

    // 0x180707eeb: mov r8, rdi
    r8 = v3585;

    // 0x180707f00: mov r9, r8
    r9 = v3642;

    // 0x180707f0d: mov rdi, rsi
    rdi = v2838;

    // 0x180707f10: xor rdi, rdx
    rdi = v3648;

    // 0x180707f17: mov rax, rdi
    rax = v3659;

    // 0x180707f1e: mov r8, rdi
    r8 = v3659;

    // 0x180707f33: mov rdx, r11
    rdx = v3312;

    // 0x180707f3c: mov r11, r9
    r11 = v3646;

    // 0x180707f6a: mov r8, rsi
    r8 = v2838;

    // 0x180707f6d: xor r8, rdi
    r8 = v3760;

    // 0x180707f74: mov rax, r8
    rax = v3771;

    // 0x180707f7b: mov r9, r8
    r9 = v3771;

    // 0x180707fb7: mov r10, rax
    r10 = v3864;

    // 0x180707fcb: mov r8, rsi
    r8 = v2838;

    // 0x180707fce: xor r8, rdi
    r8 = v3879;

    // 0x180707fd5: mov rax, r8
    rax = v3890;

    // 0x180707fdc: mov r9, r8
    r9 = v3890;

    // 0x180708024: imul rdx, rax
    rdx = v3705;

    // 0x180708028: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3326;

    // 0x18070802f: add r15, rdx
    r15 = v4001;

    // 0x180708032: imul r15, qword ptr [rbp - 0x38]
    r15 = v4015;

    // 0x18070806d: mov rax, rsi
    rax = v2838;

    // 0x18070807a: mov rdx, rsi
    rdx = v2838;

    // 0x180708098: mov rdx, rcx
    rdx = v4162;

    // 0x18070809f: or r12, rdx
    r12 = v4102;

    // 0x1807080a2: mov rdx, rsi
    rdx = v2838;

    // 0x1807080d9: mov rdi, rsi
    rdi = v2838;

    // 0x1807080dc: xor rdi, r9
    rdi = v4242;

    // 0x1807080e3: mov rax, rdi
    rax = v4253;

    // 0x1807080f5: mov r8, rdi
    r8 = v4253;

    // 0x180708103: or r12, r10
    r12 = v4235;

    // 0x180708110: mov rax, rsi
    rax = v2838;

    // 0x180708113: xor rax, r10
    rax = v4310;

    // 0x18070811a: mov rdx, rax
    rdx = v4321;

    // 0x180708121: mov r11, rax
    r11 = v4321;

    // 0x18070816c: mov rdi, rsi
    rdi = v2838;

    // 0x18070816f: xor rdi, rdx
    rdi = v4421;

    // 0x180708176: mov rax, rdi
    rax = v4432;

    // 0x18070817d: mov r8, rdi
    r8 = v4432;

    // 0x18070819c: mov r9, r11
    r9 = v4372;

    // 0x1807081bf: mov r11, rax
    r11 = v4527;

    // 0x1807081d3: mov rdi, rsi
    rdi = v2838;

    // 0x1807081d6: xor rdi, rdx
    rdi = v4542;

    // 0x1807081dd: mov rax, rdi
    rax = v4553;

    // 0x1807081e4: mov r8, rdi
    r8 = v4553;

    // 0x180708230: mov rax, rcx
    rax = v4653;

    // 0x180708236: imul rax, rdx
    rax = v4657;

    // 0x180708241: add r12, rax
    r12 = v4665;

    // 0x180708244: mov r8, rcx
    r8 = v4653;

    // 0x180708247: mov rdi, rsi
    rdi = v2838;

    // 0x18070824a: sub r8, rsi
    r8 = v4696;

    // 0x18070824d: mov r9, qword ptr [rbp - 0x40]
    r9 = v3290;

    // 0x180708251: mov rax, r9
    rax = v4708;

    // 0x180708258: mov r10, qword ptr [rbp - 0x60]
    r10 = v3983;

    // 0x18070825c: mov rcx, r10
    rcx = v4716;

    // 0x18070825f: imul rcx, r8
    rcx = v4700;

    // 0x180708263: sub rcx, rax
    rcx = v4720;

    // 0x180708266: imul r8, rdx
    r8 = v4700;

    // 0x18070826a: sub r8, rax
    r8 = v4732;

    // 0x18070826d: add rax, rsi
    rax = v2838;

    // 0x180708277: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3392;

    // 0x18070827b: imul rcx, rsi
    rcx = v4724;

    // 0x18070827f: add rax, rcx
    rax = v4765;

    // 0x18070828c: mov r11, r8
    r11 = v4788;

    // 0x1807082b9: imul rdx, rsi
    rdx = v4826;

    // 0x1807082dd: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2673;

    // 0x1807082e4: mov rcx, qword ptr [rsi + 0x50]
    rcx = v2234;

    // 0x180708302: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4069;

    // 0x18070830d: add rcx, r8
    rcx = v4906;

    // 0x18070834b: mov r11, rbx
    r11 = v4914;

    // 0x18070835f: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2840;

    // 0x180708371: or rax, rcx
    rax = v5013;

    // 0x180708379: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2911;

    // 0x180708394: or rax, rcx
    rax = v5092;

    // 0x18070839e: mov rcx, r8
    rcx = v5106;

    // 0x1807083a8: add rcx, rax
    rcx = v5099;

    // 0x1807083ab: mov rdi, rcx
    rdi = v5122;

    // 0x1807083c0: mov r12, qword ptr [rbp - 0x48]
    r12 = v3434;

    // 0x1807083c8: mov rdx, rcx
    rdx = v5162;

    // 0x1807083cf: or rsi, rdx
    rsi = v5136;

    // 0x1807083dd: mov r15, qword ptr [rbp - 0x70]
    r15 = v3515;

    // 0x1807083f5: mov rcx, rsi
    rcx = v5173;

    // 0x1807083fb: or rcx, rax
    rcx = v5219;

    // 0x1807083fe: mov rdx, r8
    rdx = v5106;

    // 0x180708401: mov rax, r8
    rax = v5106;

    // 0x180708407: imul rax, r10
    rax = v5237;

    // 0x180708415: add rcx, rax
    rcx = v5245;

    // 0x180708418: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3392;

    // 0x18070841c: imul rcx, rsi
    rcx = v5268;

    // 0x180708420: mov r8, rcx
    r8 = v5278;

    // 0x180708437: mov rax, qword ptr [rbp - 0x18]
    rax = v4111;

    // 0x180708444: or r13, rax
    r13 = v5297;

    // 0x18070844d: mov rax, qword ptr [rbp - 0x10]
    rax = v4182;

    // 0x180708467: or r13, rax
    r13 = v5374;

    // 0x18070846a: mov rax, rdx
    rax = v5233;

    // 0x180708470: imul rax, qword ptr [rbp - 0x58]
    rax = v5390;

    // 0x180708478: add r13, rax
    r13 = v5398;

    // 0x180708484: mov r9, r14
    r9 = v3002;

    // 0x1807084aa: mov r14, r11
    r14 = v5005;

    // 0x1807084b3: mov rax, qword ptr [rbp - 0xa0]
    rax = v2838;

    // 0x1807084d2: mov rbx, r11
    rbx = v5569;

    // 0x1807084d9: or rcx, rbx
    rcx = v5545;

    // 0x1807084e8: mov r11, qword ptr [rbp - 0x80]
    r11 = v2911;

    // 0x180708503: or rcx, rdx
    rcx = v5624;

    // 0x18070850d: mov rdi, r8
    rdi = v5638;

    // 0x180708518: add rdi, rcx
    rdi = v5631;

    // 0x180708536: or rcx, rdx
    rcx = v5666;

    // 0x18070855b: or rcx, rdx
    rcx = v5743;

    // 0x18070855e: mov rdx, r8
    rdx = v5638;

    // 0x180708561: mov r15, r8
    r15 = v5638;

    // 0x180708567: imul rdx, r10
    rdx = v5761;

    // 0x18070856e: add rcx, rdx
    rcx = v5769;

    // 0x180708571: mov r8, qword ptr [rbp - 0x38]
    r8 = v3392;

    // 0x180708575: imul rcx, r8
    rcx = v5781;

    // 0x180708580: mov r10, rdx
    r10 = v5795;

    // 0x180708583: mov rsi, rdx
    rsi = v5795;

    // 0x180708596: mov rbx, r14
    rbx = v5517;

    // 0x1807085de: mov r8, qword ptr [rbp - 0x18]
    r8 = v4111;

    // 0x1807085ee: or rax, rcx
    rax = v5926;

    // 0x1807085f6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4182;

    // 0x180708611: or rax, rcx
    rax = v6005;

    // 0x180708614: mov rdi, r15
    rdi = v5759;

    // 0x180708617: mov rcx, r15
    rcx = v5759;

    // 0x180708620: mov r14, qword ptr [rbp - 0x58]
    r14 = v4646;

    // 0x180708624: imul rcx, r14
    rcx = v6023;

    // 0x180708657: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2838;

    // 0x18070866f: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2840;

    // 0x18070867f: or rsi, rcx
    rsi = v6106;

    // 0x180708685: mov rcx, r11
    rcx = v5603;

    // 0x18070869f: or rsi, rcx
    rsi = v6172;

    // 0x1807086a2: mov rdx, r15
    rdx = v5759;

    // 0x1807086ad: mov rcx, rsi
    rcx = v6188;

    // 0x1807086b0: mov r10, rsi
    r10 = v6188;

    // 0x1807086ba: mov r9, rcx
    r9 = v6224;

    // 0x1807086d8: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3434;

    // 0x1807086de: mov rbx, rsi
    rbx = v6275;

    // 0x1807086e5: or r11, rbx
    r11 = v6249;

    // 0x1807086f3: mov r15, qword ptr [rbp - 0x70]
    r15 = v3515;

    // 0x18070870e: or r11, rcx
    r11 = v6336;

    // 0x180708711: mov rcx, rdi
    rcx = v6019;

    // 0x180708714: mov rbx, rdi
    rbx = v6019;

    // 0x18070871a: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3983;

    // 0x18070871e: imul rcx, rdi
    rcx = v6354;

    // 0x180708725: mov r11, r9
    r11 = v6232;

    // 0x180708728: sub r11, rdx
    r11 = v6376;

    // 0x18070872b: add rdx, r10
    rdx = v6211;

    // 0x180708731: mov r10, qword ptr [rbp - 0x38]
    r10 = v3392;

    // 0x180708735: imul rcx, r10
    rcx = v6394;

    // 0x18070875b: or rax, rdx
    rax = v6429;

    // 0x180708764: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4182;

    // 0x18070877f: or rax, rdx
    rax = v6506;

    // 0x180708782: mov rdx, rbx
    rdx = v6352;

    // 0x180708788: imul rdx, r14
    rdx = v6522;

    // 0x180708795: mov r9, rdx
    r9 = v6550;

    // 0x1807087a2: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5429;

    // 0x1807087cd: imul rdx, r10
    rdx = v6601;

    // 0x18070880c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4069;

    // 0x180708817: add rcx, rsi
    rcx = v6677;

    // 0x18070883e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3434;

    // 0x18070884b: or rdx, rcx
    rdx = v6729;

    // 0x180708854: mov rax, qword ptr [rbp - 0x78]
    rax = v3326;

    // 0x180708858: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4023;

    // 0x180708867: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2673;

    // 0x18070886e: mov rcx, qword ptr [r11]
    rcx = v2710;

    // 0x180708875: mov rcx, qword ptr [r11 + 0x78]
    rcx = v2048;

    // 0x180708880: mov rcx, qword ptr [r11 + 0x80]
    rcx = v2049;

    // 0x18070888e: mov rcx, qword ptr [r11 + 0xb8]
    rcx = v2054;

    // 0x18070889c: mov rcx, qword ptr [r11 + 0x120]
    rcx = v2058;

    // 0x1807088dc: mov rcx, qword ptr [r11 + 0x178]
    rcx = v2057;

    // 0x1807088ff: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4947;

    // 0x18070891f: or rdx, rax
    rdx = v6959;

    // 0x180708922: mov rax, rbx
    rax = v6352;

    // 0x180708928: imul rax, rdi
    rax = v6984;

    // 0x180708936: mov r9, qword ptr [rbp - 0x100]
    r9 = v4971;

    // 0x180708946: imul rdx, r10
    rdx = v7016;

    // 0x180708959: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4111;

    // 0x180708966: or rax, rsi
    rax = v7032;

    // 0x18070896c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4182;

    // 0x180708989: or rax, rsi
    rax = v7098;

    // 0x180708992: imul rbx, r14
    rbx = v7121;

    // 0x1807089a3: add rdx, rax
    rdx = v7157;

    // 0x1807089b4: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5429;

    // 0x1807089e3: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6188;

    // 0x1807089ea: mov rcx, rsi
    rcx = v7238;

    // 0x1807089f0: imul rcx, r10
    rcx = v7269;

    // 0x1807089f4: imul rax, r10
    rax = v7259;

    // 0x1807089f8: mov rsi, rax
    rsi = v7281;

    // 0x1807089fe: mov r9, rcx
    r9 = v7277;

    // 0x180708a25: sbb rbx, r12
    rbx = v7333;

    // 0x180708a2b: sbb rbx, rcx
    rbx = v7335;

    // 0x180708a50: add rcx, rsi
    rcx = v7287;

    // 0x180708a61: mov rax, qword ptr [rbp - 0xd0]
    rax = v4769;

    // 0x180708a68: mov rcx, qword ptr [rbp - 0x180]
    rcx = v4920;

    // 0x180708a6f: mov rdx, qword ptr [rbp - 0x178]
    rdx = v4990;

    // 0x180708a84: mov rsi, r12
    rsi = v6098;

    // 0x180708a87: xor rsi, rdi
    rsi = v7442;

    // 0x180708a8e: mov rax, rsi
    rax = v7453;

    // 0x180708a95: mov r9, rsi
    r9 = v7453;

    // 0x180708ab7: mov rbx, r12
    rbx = v6098;

    // 0x180708aba: xor rbx, r11
    rbx = v7495;

    // 0x180708ac1: mov rax, rbx
    rax = v7506;

    // 0x180708ac8: mov rsi, rbx
    rsi = v7506;

    // 0x180708aee: mov r15, r12
    r15 = v6098;

    // 0x180708af1: xor r15, rbx
    r15 = v7561;

    // 0x180708af8: mov rax, r15
    rax = v7572;

    // 0x180708aff: mov r11, r15
    r11 = v7572;

    // 0x180708b2e: mov rbx, r12
    rbx = v6098;

    // 0x180708b31: xor rbx, r9
    rbx = v7633;

    // 0x180708b38: mov rax, rbx
    rax = v7644;

    // 0x180708b3f: mov r15, rbx
    r15 = v7644;

    // 0x180708b85: mov rbx, r12
    rbx = v6098;

    // 0x180708b88: xor rbx, r11
    rbx = v7729;

    // 0x180708b8f: mov rax, rbx
    rax = v7740;

    // 0x180708b96: mov r15, rbx
    r15 = v7740;

    // 0x180708ba4: mov rax, qword ptr [rbp - 0xb8]
    rax = v5130;

    // 0x180708bab: mov rcx, qword ptr [rbp - 0x158]
    rcx = v5278;

    // 0x180708be5: mov r8, r12
    r8 = v6098;

    // 0x180708be8: xor r8, rsi
    r8 = v7828;

    // 0x180708bef: mov rax, r8
    rax = v7839;

    // 0x180708bf6: mov r14, r8
    r14 = v7839;

    // 0x180708c03: shr r14, cl
    r14 = v7858;

    // 0x180708c1e: mov r8, r14
    r8 = v7903;

    // 0x180708c2c: mov rax, qword ptr [rbp - 0x28]
    rax = v5429;

    // 0x180708c30: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3392;

    // 0x180708c44: sub rsi, rdi
    rsi = v7949;

    // 0x180708c47: imul rsi, rax
    rsi = v7951;

    // 0x180708c4b: add rsi, rdi
    rsi = v7959;

    // 0x180708c5b: mov r10, r12
    r10 = v6098;

    // 0x180708c5e: xor r10, r9
    r10 = v7979;

    // 0x180708c65: mov rax, r10
    rax = v7990;

    // 0x180708c6c: mov rdi, r10
    rdi = v7990;

    // 0x180708c76: shr rdi, cl
    rdi = v8007;

    // 0x180708c97: mov r9, r12
    r9 = v6098;

    // 0x180708c9a: xor r9, r8
    r9 = v8044;

    // 0x180708ca1: mov rax, r9
    rax = v8055;

    // 0x180708ca8: mov r10, r9
    r10 = v8055;

    // 0x180708cbc: mov rax, qword ptr [rbp - 0x60]
    rax = v3983;

    // 0x180708cc0: mov r11, rdx
    r11 = v7929;

    // 0x180708cca: imul r13, rax
    r13 = v8025;

    // 0x180708cf5: mov r9, r12
    r9 = v6098;

    // 0x180708cf8: xor r9, r8
    r9 = v8160;

    // 0x180708cff: mov rax, r9
    rax = v8171;

    // 0x180708d06: mov r10, r9
    r10 = v8171;

    // 0x180708d32: mov rax, qword ptr [rbp - 0xc8]
    rax = v5855;

    // 0x180708d39: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5909;

    // 0x180708d5e: mov r11, r12
    r11 = v6098;

    // 0x180708d61: xor r11, r10
    r11 = v8265;

    // 0x180708d68: mov rax, r11
    rax = v8276;

    // 0x180708d6f: mov r15, r11
    r15 = v8276;

    // 0x180708d7c: mov rax, qword ptr [rbp - 0xe0]
    rax = v5809;

    // 0x180708d83: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5838;

    // 0x180708d95: mov rcx, qword ptr [rbp - 0x170]
    rcx = v6064;

    // 0x180708d9c: mov rdx, qword ptr [rbp - 0x168]
    rdx = v6083;

    // 0x180708dd4: mov rdx, rax
    rdx = v8385;

    // 0x180708de5: mov r11, r12
    r11 = v6098;

    // 0x180708de8: mov r10, r12
    r10 = v6098;

    // 0x180708deb: xor r10, r9
    r10 = v8405;

    // 0x180708df2: mov rax, r10
    rax = v8418;

    // 0x180708df9: mov r8, r10
    r8 = v8418;

    // 0x180708e16: mov rdi, r13
    rdi = v8469;

    // 0x180708e23: mov r9, r12
    r9 = v6098;

    // 0x180708e26: xor r9, rsi
    r9 = v8487;

    // 0x180708e2d: mov rax, r9
    rax = v8498;

    // 0x180708e34: mov r10, r9
    r10 = v8498;

    // 0x180708e6f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5429;

    // 0x180708e75: mov r15, qword ptr [rbp - 0xa8]
    r15 = v4069;

    // 0x180708e7f: mov rcx, rdi
    rcx = v8485;

    // 0x180708e86: add rdi, r12
    rdi = v8485;

    // 0x180708eab: sub r10, r12
    r10 = v8648;

    // 0x180708eae: sub r10, rsi
    r10 = v8656;

    // 0x180708ebb: mov rax, r11
    rax = v8407;

    // 0x180708ebe: xor rax, rsi
    rax = v8672;

    // 0x180708ec5: mov r9, rax
    r9 = v8683;

    // 0x180708ecc: mov r8, rax
    r8 = v8683;

    // 0x180708ef2: xor r11, rbx
    r11 = v8726;

    // 0x180708ef9: mov r14, r11
    r14 = v8735;

    // 0x180708f00: mov r10, r11
    r10 = v8735;

    // 0x180708f24: mov rax, qword ptr [rbp - 0x58]
    rax = v4646;

    // 0x180708f28: mov rdx, r15
    rdx = v8580;

    // 0x180708f5b: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2838;

    // 0x180708f62: mov r11, r14
    r11 = v8864;

    // 0x180708f65: xor r11, r8
    r11 = v8862;

    // 0x180708f6c: mov rax, r11
    rax = v8875;

    // 0x180708f73: mov rbx, r11
    rbx = v8875;

    // 0x180708f81: mov rax, qword ptr [rbp - 0xe8]
    rax = v6408;

    // 0x180708f88: mov rcx, qword ptr [rbp - 0x190]
    rcx = v6691;

    // 0x180708f8f: mov r15, qword ptr [rbp - 0x188]
    r15 = v6710;

    // 0x180708fde: mov rbx, r14
    rbx = v8864;

    // 0x180708fe1: mov rsi, r14
    rsi = v8864;

    // 0x180708fe4: xor rbx, r11
    rbx = v8986;

    // 0x180708feb: mov rax, rbx
    rax = v8999;

    // 0x180708ff2: mov r14, rbx
    r14 = v8999;

    // 0x18070900a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7169;

    // 0x18070903e: mov r14, rax
    r14 = v9103;

    // 0x18070904b: mov rbx, rsi
    rbx = v8990;

    // 0x18070904e: xor rbx, r11
    rbx = v9112;

    // 0x180709055: mov rax, rbx
    rax = v9123;

    // 0x18070905c: mov r15, rbx
    r15 = v9123;

    // 0x180709074: mov rax, r15
    rax = v9167;

    // 0x18070907b: sub rax, r12
    rax = v9176;

    // 0x18070907e: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v8633;

    // 0x180709085: sub rax, rdx
    rax = v9184;

    // 0x180709088: sub rax, r9
    rax = v9194;

    // 0x18070909c: add rdi, rdx
    rdi = v9220;

    // 0x18070909f: add rdi, r9
    rdi = v9228;

    // 0x1807090b7: add rax, rcx
    rax = v9246;

    // 0x1807090be: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v6812;

    // 0x1807090c5: mov rdi, qword ptr [rbp - 0x198]
    rdi = v6851;

    // 0x1807090cc: sub rsi, rdi
    rsi = t1;

    // 0x1807090cf: or r14, qword ptr [rbp - 0x58]
    r14 = v8807;

    // 0x1807090d3: mov r9, r14
    r9 = v9300;

    // 0x1807090e4: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8103;

    // 0x1807090e8: mov r12, qword ptr [rbp - 0x40]
    r12 = v8385;

    // 0x1807090ec: or rdx, r12
    rdx = v9322;

    // 0x1807090f6: mov r11, rdx
    r11 = v9326;

    // 0x180709103: or rcx, r9
    rcx = v9357;

    // 0x180709106: mov rdx, r9
    rdx = v9307;

    // 0x18070910d: imul rcx, rsi
    rcx = v9292;

    // 0x180709111: add rcx, rdi
    rcx = t2;

    // 0x18070911e: mov r13, qword ptr [rbp - 0x28]
    r13 = v5429;

    // 0x180709142: imul r9, qword ptr [rbp - 0x20]
    r9 = v9426;

    // 0x18070914a: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v6825;

    // 0x180709151: sub rsi, r9
    rsi = t3;

    // 0x18070915e: add rdi, rsi
    rdi = t4;

    // 0x180709161: mov r10, r11
    r10 = v9344;

    // 0x180709164: imul r10, rdi
    r10 = v9458;

    // 0x180709178: sub r11, r10
    r11 = t5;

    // 0x180709185: add rbx, r11
    rbx = t6;

    // 0x180709188: sub rdi, r10
    rdi = t7;

    // 0x18070918b: add r10, r9
    r10 = t8;

    // 0x180709193: sub rdi, rbx
    rdi = v9507;

    // 0x180709196: add r10, rbx
    r10 = v9515;

    // 0x1807091a3: add r9, r10
    r9 = t9;

    // 0x1807091aa: add r9, rdi
    r9 = v9545;

    // 0x1807091ad: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v4615;

    // 0x1807091b4: or rdi, qword ptr [rbp - 0x1e8]
    rdi = v4392;

    // 0x1807091bb: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v6838;

    // 0x1807091c2: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2838;

    // 0x1807091c9: sub rsi, rdx
    rsi = v9574;

    // 0x1807091cc: or rdi, qword ptr [rbp - 0x1e0]
    rdi = v4509;

    // 0x1807091d6: mov rdi, qword ptr [rbp - 0x200]
    rdi = v3846;

    // 0x1807091dd: or rdi, qword ptr [rbp - 0x208]
    rdi = v3731;

    // 0x1807091ec: mov r8, qword ptr [rbp - 0x140]
    r8 = v3362;

    // 0x1807091f6: or rdi, qword ptr [rbp - 0x1f8]
    rdi = v3952;

    // 0x1807091fd: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2673;

    // 0x180709204: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9269;

    // 0x180709217: setne cl
    rcx = t10;

    // 0x18070921a: or cl, r8b
    rcx = t10;

    // 0x18070921d: and cl, bl
    rcx = t10;

    // 0x180709231: add rcx, rdx
    rcx = v9576;

    // 0x18070923b: mov r10, qword ptr [rbp - 0x50]
    r10 = v6188;

    // 0x18070923f: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v6877;

    // 0x180709249: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v6864;

    // 0x180709253: mov r13, rdx
    r13 = v9576;

    // 0x180709262: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4069;

    // 0x180709281: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3392;

    // 0x180709297: mov r11, qword ptr [rbp - 0x210]
    r11 = v3864;

    // 0x1807092a8: mov rcx, rsi
    rcx = v9770;

    // 0x1807092ab: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5429;

    // 0x1807092bd: mov r12, qword ptr [rbp - 0x1f0]
    r12 = v4527;

    // 0x1807092de: mov rax, rcx
    rax = v9919;

    // 0x1807092e1: mul rdi
    rax = v9741;

    // 0x1807092e4: mov rdi, rax
    rdi = v9928;

    // 0x1807092e7: mov r8, rdx
    r8 = v9929;

    // 0x1807092ea: mov rax, r9
    rax = v9751;

    // 0x1807092ed: imul rax, rcx
    rax = v9937;

    // 0x1807092f1: add r8, rax
    r8 = v9939;

    // 0x1807092fa: mov rax, qword ptr [rbp - 0x70]
    rax = v6903;

    // 0x1807092fe: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v7192;

    // 0x180709312: mov r14, qword ptr [rbp - 0x78]
    r14 = v6890;

    // 0x180709330: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3362;

    // 0x180709337: or rdx, rax
    rdx = v10011;

    // 0x18070933a: mov rax, r11
    rax = v9835;

    // 0x18070933f: or rax, rdx
    rax = v10029;

    // 0x180709342: mov r11, rax
    r11 = v10036;

    // 0x18070934c: add rdx, r11
    rdx = v10050;

    // 0x18070934f: mov r11, qword ptr [rbp - 0xf0]
    r11 = v7307;

    // 0x180709366: sub r11, rax
    r11 = v10064;

    // 0x180709369: sbb rsi, rdx
    rsi = v10074;

    // 0x180709386: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9846;

    // 0x180709392: sub r9, rax
    r9 = v9993;

    // 0x180709395: sbb r14, rdx
    r14 = v10001;

    // 0x180709398: sub r9, r10
    r9 = v10128;

    // 0x18070939b: sbb r14, r11
    r14 = v10136;

    // 0x1807093a6: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v7219;

    // 0x1807093ad: add rsi, rax
    rsi = v10045;

    // 0x1807093b7: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x1807093c6: add rsi, r10
    rsi = v10124;

    // 0x1807093d4: add rsi, r9
    rsi = v10164;

    // 0x1807093fb: mov r11, qword ptr [rbp - 0x138]
    r11 = v4875;

    // 0x180709402: mov rax, r11
    rax = v10274;

    // 0x180709405: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6188;

    // 0x180709413: mov r8, qword ptr [rbp - 0x20]
    r8 = v7931;

    // 0x180709417: imul rdx, r8
    rdx = v10288;

    // 0x18070941e: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6224;

    // 0x18070942b: add rdi, r13
    rdi = v10320;

    // 0x18070942e: mov r9, qword ptr [rbp - 0x110]
    r9 = v9326;

    // 0x180709435: imul r9, rdi
    r9 = v10336;

    // 0x180709449: mov rax, rsi
    rax = v10310;

    // 0x180709452: mov r9, qword ptr [rbp - 0x30]
    r9 = v8620;

    // 0x18070945a: add rax, rdx
    rax = v10388;

    // 0x18070945d: sub rdi, rdx
    rdi = v10378;

    // 0x180709465: add rdi, rax
    rdi = v10392;

    // 0x180709468: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6931;

    // 0x18070946f: sub rdx, r13
    rdx = v10420;

    // 0x180709472: mov rax, qword ptr [rbp - 0x98]
    rax = v6918;

    // 0x180709479: sbb rax, 0
    rax = v10430;

    // 0x180709481: mov rsi, rax
    rsi = v10440;

    // 0x180709484: mov rax, rcx
    rax = v9919;

    // 0x18070948a: add rax, r13
    rax = v9759;

    // 0x1807094a8: mov rdx, qword ptr [rbp - 0x108]
    rdx = v7903;

    // 0x1807094af: mov rcx, qword ptr [rbp - 0x118]
    rcx = v8554;

    // 0x1807094c6: mov r10, qword ptr [rbp - 0x58]
    r10 = v8807;

    // 0x1807094d1: sub r15, rax
    r15 = v10530;

    // 0x1807094e5: add rdx, rax
    rdx = v10556;

    // 0x1807094f5: mov rbx, qword ptr [rbp - 0x18]
    rbx = v9110;

    // 0x1807094fd: add rax, rcx
    rax = v10574;

    // 0x180709512: mov rcx, qword ptr [rbp - 0x120]
    rcx = v7874;

    // 0x180709535: add rcx, rdx
    rcx = v10621;

    // 0x180709538: imul rcx, r8
    rcx = v10623;

    // 0x18070954c: imul rsi, qword ptr [rbp - 0x60]
    rsi = v10645;

    // 0x180709566: sub rdx, rdi
    rdx = v10657;

    // 0x18070957a: sub rdx, r8
    rdx = v10679;

    // 0x18070958e: sub rdx, r9
    rdx = v10701;

    // 0x1807095a2: add rax, r11
    rax = v10274;

    // 0x1807095ab: add rax, rdi
    rax = v10761;

    // 0x1807095ae: add rax, r8
    rax = v10769;

    // 0x1807095b1: add rax, r9
    rax = v10777;

    // 0x1807095b4: add rax, r10
    rax = v10785;

    // 0x1807095cf: pop rbp
    rbp = v2057;

    // 0x180834017: mov rbp, rsp
    rbp = v10832;

    // 0x180834021: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v9718;

    // 0x18083402d: mov r11, rcx
    r11 = v10854;

    // 0x180834030: mov r8, rcx
    r8 = v10854;

    // 0x180834054: or r11, rcx
    r11 = v10882;

    // 0x180834057: mov rsi, qword ptr [r12 + 0x198]
    rsi = v10588;

    // 0x180834087: mov rbx, r10
    rbx = v10954;

    // 0x18083408d: imul rbx, rdi
    rbx = v10958;

    // 0x1808340cf: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1808340d4: add rax, r9
    rax = t11;

    // 0x1808340de: imul r15, rdi
    r15 = v11027;

    // 0x180834116: mov rax, qword ptr [r12]
    rax = v9638;

    // 0x180834121: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18083412d: mov rax, qword ptr [r12 + 0x78]
    rax = v9388;

    // 0x180834139: mov rax, qword ptr [r12 + 0x80]
    rax = v9557;

    // 0x180834148: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180834154: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180834160: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18083416f: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x18083417b: mov rax, qword ptr [r12 + 0x148]
    rax = v9959;

    // 0x18083418a: mov rax, qword ptr [r12 + 0x140]
    rax = v9951;

    // 0x180834199: mov rax, qword ptr [r12 + 0x150]
    rax = v10226;

    // 0x1808341a5: mov rax, qword ptr [r12 + 0x158]
    rax = v10234;

    // 0x1808341b1: mov rcx, qword ptr [r12 + 0x170]
    rcx = v10412;

    // 0x1808341b9: mov rax, qword ptr [r12 + 0x188]
    rax = v10461;

    // 0x1808341c8: mov rax, qword ptr [r12 + 0x180]
    rax = v10453;

    // 0x1808341d7: mov rax, qword ptr [rbx + r11]
    rax = v6615;

    // 0x1808341e2: mov r11, rcx
    r11 = v11267;

    // 0x1808341eb: imul r11, rdx
    r11 = v11318;

    // 0x180834213: mov r14, rcx
    r14 = v11267;

    // 0x180834233: imul r15, rdx
    r15 = v11378;

    // 0x180834245: imul r11, r13
    r11 = v11418;

    // 0x18083426a: imul r11, rdi
    r11 = v11460;

    // 0x180834287: mov r12, rcx
    r12 = v11267;

    // 0x1808342a1: or r15, r12
    r15 = v11485;

    // 0x1808342a4: mov r14, rcx
    r14 = v11267;

    // 0x1808342cd: add rbx, rax
    rbx = v11603;

    // 0x1808342d0: imul rbx, rdx
    rbx = v11611;

    // 0x1808342e7: mov r11, rcx
    r11 = v11267;

    // 0x18083430e: imul r14, rdx
    r14 = v11671;

    // 0x180834318: imul rbx, r13
    rbx = v11701;

    // 0x18083433d: imul rbx, rdi
    rbx = v11743;

    // 0x180834361: imul r11, rdx
    r11 = v11782;

    // 0x180834392: imul r14, rdx
    r14 = v11821;

    // 0x180834396: mov rcx, rdx
    rcx = v11107;

    // 0x1808343a7: imul r11, r13
    r11 = v11863;

    // 0x1808343cc: imul rbx, rdi
    rbx = v11905;

    // 0x1808343d0: mov rdx, rdi
    rdx = v10952;

    // 0x1808343f3: mov rdi, rcx
    rdi = v11843;

    // 0x1808343f6: imul r11, rcx
    r11 = v11946;

    // 0x18083440a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11163;

    // 0x18083440e: sub rcx, rax
    rcx = t12;

    // 0x18083441b: add rbx, rcx
    rbx = t13;

    // 0x18083442b: imul rbx, rdi
    rbx = v11989;

    // 0x18083442f: mov r14, rdi
    r14 = v11954;

    // 0x180834432: add rcx, rbx
    rcx = t14;

    // 0x180834440: imul r11, r13
    r11 = v12031;

    // 0x180834448: mov r12, qword ptr [rbp - 0x60]
    r12 = v10854;

    // 0x18083444c: sub r10, r12
    r10 = v10954;

    // 0x180834452: mov rax, qword ptr [rbp - 0xa0]
    rax = v11077;

    // 0x180834459: or rax, r13
    rax = v11355;

    // 0x18083445c: imul rax, r9
    rax = v12064;

    // 0x18083446a: add rcx, r12
    rcx = v12085;

    // 0x180834499: imul rcx, rdx
    rcx = v12152;

    // 0x1808344bd: imul rax, r14
    rax = v12191;

    // 0x1808344fb: imul r9, r14
    r9 = v12239;

    // 0x18083450d: imul rax, r13
    rax = v12279;

    // 0x180834532: imul rcx, rdx
    rcx = v12321;

    // 0x18083455a: imul rdi, r14
    rdi = v12371;

    // 0x18083457e: mov rbx, rax
    rbx = v12393;

    // 0x1808345c2: imul r11, rdx
    r11 = v12459;

    // 0x1808345d6: imul r15, r14
    r15 = v12498;

    // 0x180834603: imul rcx, rdx
    rcx = v12537;

    // 0x180834614: mov r9, qword ptr [rbp - 0x40]
    r9 = v11176;

    // 0x180834618: sub r9, r12
    r9 = v12569;

    // 0x180834631: add r8, r12
    r8 = v12520;

    // 0x180834637: imul rdx, r13
    rdx = v12605;

    // 0x18083464d: imul rdi, r13
    rdi = v12662;

    // 0x180834658: imul rax, r14
    rax = v12432;

    // 0x180834682: imul r15, r13
    r15 = v12739;

    // 0x180834686: mov r9, rsi
    r9 = v10919;

    // 0x1808346bd: mov rcx, r12
    rcx = v12054;

    // 0x1808346d1: mov r11, rcx
    r11 = v12846;

    // 0x1808346d8: or rsi, r11
    rsi = v12813;

    // 0x1808346db: mov r11, r12
    r11 = v12054;

    // 0x1808346de: mov r14, r12
    r14 = v12054;

    // 0x180834709: or r10, rcx
    r10 = v12907;

    // 0x180834713: mov rsi, qword ptr [rbp - 0x48]
    rsi = v11241;

    // 0x180834717: sub r10, rsi
    r10 = v12923;

    // 0x18083471a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v11254;

    // 0x18083471e: sbb r14, rcx
    r14 = v12872;

    // 0x18083472c: imul r10, r13
    r10 = v12943;

    // 0x180834730: add r10, rsi
    r10 = v12976;

    // 0x180834752: mov r10, qword ptr [rbp - 0x98]
    r10 = v11295;

    // 0x180834759: mov rdi, r10
    rdi = v13031;

    // 0x180834763: mov rdx, rdi
    rdx = v13042;

    // 0x180834771: mov r8, rdi
    r8 = v13042;

    // 0x180834785: mov r12, r8
    r12 = v13099;

    // 0x180834792: mov r8, r10
    r8 = v13031;

    // 0x18083479c: mov rdx, r8
    rdx = v13116;

    // 0x1808347a3: mov rdi, r8
    rdi = v13116;

    // 0x1808347bd: mov r14, r10
    r14 = v13031;

    // 0x1808347c7: mov rdx, r14
    rdx = v13167;

    // 0x1808347ce: mov r8, r14
    r8 = v13167;

    // 0x1808347f3: mov r11, r10
    r11 = v13031;

    // 0x1808347fd: mov rdx, r11
    rdx = v13233;

    // 0x180834804: mov r14, r11
    r14 = v13233;

    // 0x180834860: mov r14, r10
    r14 = v13031;

    // 0x18083486a: mov rdx, r14
    rdx = v13357;

    // 0x180834871: mov r12, r14
    r12 = v13357;

    // 0x1808348a0: mov r13, rax
    r13 = v13422;

    // 0x1808348b1: mov rbx, qword ptr [rbp - 0x88]
    rbx = v11267;

    // 0x1808348b8: mov rdi, rbx
    rdi = v13444;

    // 0x1808348bb: xor rdi, r11
    rdi = v13442;

    // 0x1808348c2: mov rdx, rdi
    rdx = v13455;

    // 0x1808348d2: mov r8, rdi
    r8 = v13455;

    // 0x1808348ec: mov r12, rbx
    r12 = v13444;

    // 0x1808348ef: xor r12, r14
    r12 = v13515;

    // 0x1808348f6: mov rdx, r12
    rdx = v13526;

    // 0x1808348fd: mov rdi, r12
    rdi = v13526;

    // 0x180834922: mov r14, rbx
    r14 = v13444;

    // 0x180834925: xor r14, r11
    r14 = v13581;

    // 0x18083492c: mov rdx, r14
    rdx = v13592;

    // 0x180834933: mov r12, r14
    r12 = v13592;

    // 0x18083494d: mov r10, rcx
    r10 = v13627;

    // 0x180834979: mov rdx, qword ptr [rbp - 0x38]
    rdx = v11917;

    // 0x18083498c: sub r8, rsi
    r8 = v13700;

    // 0x180834996: imul r8, rcx
    r8 = v13702;

    // 0x18083499a: mov rcx, r10
    rcx = v13634;

    // 0x1808349b1: mov r12, rbx
    r12 = v13444;

    // 0x1808349b4: xor r12, r14
    r12 = v13745;

    // 0x1808349bb: mov rdx, r12
    rdx = v13756;

    // 0x1808349c2: mov r13, r12
    r13 = v13756;

    // 0x1808349fb: mov r10, rdx
    r10 = v13833;

    // 0x180834a0c: mov r14, rbx
    r14 = v13444;

    // 0x180834a0f: xor r14, r11
    r14 = v13853;

    // 0x180834a16: mov rdx, r14
    rdx = v13864;

    // 0x180834a1d: mov r12, r14
    r12 = v13864;

    // 0x180834a3b: add r8, rsi
    r8 = v13723;

    // 0x180834a3e: mov rax, r12
    rax = v13908;

    // 0x180834a55: add rcx, r8
    rcx = v13926;

    // 0x180834a58: mov r13, rcx
    r13 = v13958;

    // 0x180834a65: mov rdi, rbx
    rdi = v13444;

    // 0x180834a68: xor rdi, r8
    rdi = v13968;

    // 0x180834a6f: mov rdx, rdi
    rdx = v13979;

    // 0x180834a76: mov r10, qword ptr [rbp - 0x58]
    r10 = v12751;

    // 0x180834a81: mov r12, rdi
    r12 = v13979;

    // 0x180834a9b: mov r14, rbx
    r14 = v13444;

    // 0x180834a9e: mov rsi, rbx
    rsi = v13444;

    // 0x180834aa1: xor r14, r11
    r14 = v14038;

    // 0x180834aa8: mov rdx, r14
    rdx = v14051;

    // 0x180834aaf: mov rdi, r14
    rdi = v14051;

    // 0x180834ab9: shr rdi, cl
    rdi = v14068;

    // 0x180834ac7: mov rdx, r10
    rdx = v13992;

    // 0x180834ad4: mov r9, qword ptr [rbp - 0xc8]
    r9 = v12011;

    // 0x180834aeb: mov r10, r13
    r10 = v13966;

    // 0x180834af9: imul rdx, rcx
    rdx = v14127;

    // 0x180834b14: mov rcx, qword ptr [rbp - 0x28]
    rcx = v12753;

    // 0x180834b18: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v12796;

    // 0x180834b34: mov r12, rsi
    r12 = v14042;

    // 0x180834b37: xor r12, r11
    r12 = v14208;

    // 0x180834b3e: mov rdx, r12
    rdx = v14219;

    // 0x180834b45: mov r13, r12
    r13 = v14219;

    // 0x180834b4f: shr r13, cl
    r13 = v14236;

    // 0x180834b52: mov rcx, qword ptr [rbp - 0x10]
    rcx = v12720;

    // 0x180834b96: mov r11, rsi
    r11 = v14042;

    // 0x180834b99: xor r11, r9
    r11 = v14311;

    // 0x180834ba0: mov rdx, r11
    rdx = v14322;

    // 0x180834ba7: mov r12, r11
    r12 = v14322;

    // 0x180834bbe: mov rdx, qword ptr [rbp - 0x18]
    rdx = v12633;

    // 0x180834be7: mov rbx, rcx
    rbx = v14410;

    // 0x180834bf4: mov r11, rsi
    r11 = v14042;

    // 0x180834bf7: xor r11, r9
    r11 = v14419;

    // 0x180834bfe: mov rdx, r11
    rdx = v14430;

    // 0x180834c05: mov r13, r11
    r13 = v14430;

    // 0x180834c15: mov r14, rbx
    r14 = v14463;

    // 0x180834c26: mov rax, r13
    rax = v14494;

    // 0x180834c2c: mov rbx, qword ptr [rbp - 0x20]
    rbx = v14161;

    // 0x180834c4a: mov r9, rsi
    r9 = v14042;

    // 0x180834c4d: xor r9, r8
    r9 = v14531;

    // 0x180834c54: mov rdx, r9
    rdx = v14542;

    // 0x180834c5b: mov r10, qword ptr [rbp - 0x58]
    r10 = v12751;

    // 0x180834c66: mov rdi, r9
    rdi = v14542;

    // 0x180834c84: mov r9, rsi
    r9 = v14042;

    // 0x180834c87: xor r9, r8
    r9 = v14605;

    // 0x180834c8e: mov rdx, r9
    rdx = v14616;

    // 0x180834c95: mov r11, r9
    r11 = v14616;

    // 0x180834cc3: mov r9, rsi
    r9 = v14042;

    // 0x180834cc6: xor r9, r8
    r9 = v14676;

    // 0x180834ccd: mov rdx, r9
    rdx = v14687;

    // 0x180834cd4: mov r11, r9
    r11 = v14687;

    // 0x180834cff: mov r10, qword ptr [rbp - 0x90]
    r10 = v11355;

    // 0x180834d09: lea r8, [rbx + r15]
    r8 = v14511;

    // 0x180834d25: imul r9, rdx
    r9 = v14774;

    // 0x180834d3a: mov r12, rsi
    r12 = v14042;

    // 0x180834d3d: mov rbx, rsi
    rbx = v14042;

    // 0x180834d40: xor r12, r14
    r12 = v14808;

    // 0x180834d47: mov rsi, r12
    rsi = v14821;

    // 0x180834d4e: mov rdx, r12
    rdx = v14821;

    // 0x180834d83: mov r12, rdx
    r12 = v14895;

    // 0x180834d90: mov r10, rbx
    r10 = v14812;

    // 0x180834d93: xor r10, rsi
    r10 = v14904;

    // 0x180834d9a: mov rdx, r10
    rdx = v14915;

    // 0x180834da1: mov r11, r10
    r11 = v14915;

    // 0x180834dc0: sub r11, r15
    r11 = v14974;

    // 0x180834dea: mov rdx, r12
    rdx = v14902;

    // 0x180834df5: add rax, rcx
    rax = v15026;

    // 0x180834e07: or rsi, qword ptr [rbp - 0xa0]
    rsi = v11077;

    // 0x180834e0e: mov rax, qword ptr [rbp - 0x120]
    rax = v11037;

    // 0x180834e15: mov r12, qword ptr [rbp - 0x60]
    r12 = v10854;

    // 0x180834e19: sub rax, r12
    rax = v15097;

    // 0x180834e1c: or rdx, qword ptr [rbp - 0x18]
    rdx = v14782;

    // 0x180834e20: mov r14, qword ptr [rbp - 0x28]
    r14 = v14463;

    // 0x180834e24: or rsi, r14
    rsi = v15116;

    // 0x180834e27: or rsi, rdx
    rsi = v15109;

    // 0x180834e2a: imul rsi, rax
    rsi = v15101;

    // 0x180834e2e: add rsi, qword ptr [rbp - 0x110]
    rsi = t15;

    // 0x180834e35: mov rcx, qword ptr [rbp - 0x118]
    rcx = v11137;

    // 0x180834e3c: mov rax, qword ptr [rbp - 0x68]
    rax = v11202;

    // 0x180834e40: sub rax, rcx
    rax = t16;

    // 0x180834e43: mov r8, qword ptr [rbp - 0x40]
    r8 = v13833;

    // 0x180834e47: or r8, qword ptr [rbp - 0x50]
    r8 = v13710;

    // 0x180834e4b: mov rdi, r8
    rdi = v15158;

    // 0x180834e4e: imul rdi, rax
    rdi = v15148;

    // 0x180834e52: sub rbx, rcx
    rbx = t17;

    // 0x180834e55: sub rbx, rdi
    rbx = t18;

    // 0x180834e58: mov r15, qword ptr [rbp - 0x38]
    r15 = v14148;

    // 0x180834e5c: imul rbx, r15
    rbx = v15179;

    // 0x180834e60: add rbx, rdi
    rbx = t19;

    // 0x180834e63: add rcx, rbx
    rcx = t20;

    // 0x180834e66: sub rax, rbx
    rax = t21;

    // 0x180834e69: neg rbx
    rbx = t22;

    // 0x180834e70: add rcx, rbx
    rcx = v15201;

    // 0x180834e73: sub rax, rbx
    rax = v15209;

    // 0x180834e76: imul rax, rdx
    rax = v15237;

    // 0x180834e7a: add rax, rcx
    rax = t23;

    // 0x180834e8b: mov rbx, qword ptr [rbp - 0x58]
    rbx = v12751;

    // 0x180834e92: mov rax, qword ptr [rbp - 0x128]
    rax = v11150;

    // 0x180834e99: sub rdi, rax
    rdi = t24;

    // 0x180834ea6: add r9, rdi
    r9 = t25;

    // 0x180834ea9: imul r9, r8
    r9 = v15291;

    // 0x180834eba: add rax, r9
    rax = t26;

    // 0x180834ebd: sub r10, rax
    r10 = t27;

    // 0x180834eca: add rdi, r10
    rdi = t28;

    // 0x180834ecd: imul rdi, r15
    rdi = v15330;

    // 0x180834ed1: add r9, rdi
    r9 = t29;

    // 0x180834ed4: neg r9
    r9 = t30;

    // 0x180834ee8: sub r10, rax
    r10 = t31;

    // 0x180834eeb: sub r10, rdi
    r10 = t32;

    // 0x180834eee: sub r10, r9
    r10 = v15379;

    // 0x180834efb: add r11, r10
    r11 = t33;

    // 0x180834efe: add rdi, rax
    rdi = t34;

    // 0x180834f01: add rdi, r9
    rdi = v15405;

    // 0x180834f04: imul r11, rdx
    r11 = v15397;

    // 0x180834f08: add rdi, r11
    rdi = t35;

    // 0x180834f15: mov rax, qword ptr [rbp - 0x98]
    rax = v11295;

    // 0x180834f2e: mov rcx, qword ptr [rbp - 0x130]
    rcx = v11189;

    // 0x180834f35: add rcx, r10
    rcx = t36;

    // 0x180834f48: or r8, qword ptr [rbp - 0x48]
    r8 = v15158;

    // 0x180834f4c: imul r8, rcx
    r8 = v15449;

    // 0x180834f50: sub r11, r8
    r11 = t37;

    // 0x180834f5d: add r10, r11
    r10 = t38;

    // 0x180834f60: add r9, r8
    r9 = t39;

    // 0x180834f63: sub rcx, r8
    rcx = t40;

    // 0x180834f66: imul r10, r15
    r10 = v15495;

    // 0x180834f6a: add r9, r10
    r9 = t41;

    // 0x180834f6d: sub rcx, r10
    rcx = t42;

    // 0x180834f70: mov r15, qword ptr [rbp - 0xf8]
    r15 = v12923;

    // 0x180834f77: mov r8, r15
    r8 = v15539;

    // 0x180834f7a: mov rax, r12
    rax = v15099;

    // 0x180834f7d: sub r8, r12
    r8 = v15541;

    // 0x180834f80: imul r8, rdx
    r8 = v15545;

    // 0x180834f84: or rdx, r14
    rdx = v15109;

    // 0x180834f87: mov r12, rcx
    r12 = v15531;

    // 0x180834f8a: imul r12, rdx
    r12 = v15564;

    // 0x180834f8e: add r12, r9
    r12 = t43;

    // 0x180834f91: add r8, rax
    r8 = v15553;

    // 0x180834f94: mov r10, qword ptr [rbp - 0x140]
    r10 = v11228;

    // 0x180834f9b: sub r15, r10
    r15 = v15539;

    // 0x180834f9e: mov r9, rax
    r9 = v15543;

    // 0x180834fa1: mov rax, qword ptr [rbp - 0x148]
    rax = v11215;

    // 0x180834fa8: sbb r9, rax
    r9 = v15596;

    // 0x180834fab: mov r11, qword ptr [rbp - 0x90]
    r11 = v11355;

    // 0x180834fbd: imul r15, r11
    r15 = v15588;

    // 0x180834fc1: mov rbx, r11
    rbx = v15617;

    // 0x180834fc4: add r15, r10
    r15 = v15628;

    // 0x180834fc7: mov r11, r15
    r11 = v15634;

    // 0x180834fcd: mov rax, qword ptr [rbp - 0x88]
    rax = v11267;

    // 0x180834fe8: mov r15, qword ptr [rbp - 0xd0]
    r15 = v13809;

    // 0x180834ff6: mov cl, byte ptr [rbp - 1]
    rcx = t44;

    // 0x180834ff9: mov rax, qword ptr [rbp - 0x20]
    rax = v15070;

    // 0x180835006: mov r15, qword ptr [rbp - 0x138]
    r15 = v10186;

    // 0x18083500d: mov r14, qword ptr [rbp - 0x30]
    r14 = v15051;

    // 0x180835018: mov rsi, qword ptr [rbp - 0x68]
    rsi = v15249;

    // 0x180835043: setne sil
    rsi = t45;

    // 0x180835047: or sil, cl
    rsi = t45;

    // 0x18083504a: and sil, al
    rsi = t46;

    // 0x180835051: mov r11, qword ptr [rbp - 0x38]
    r11 = v14148;

    // 0x180835055: or rcx, r11
    rcx = v15811;

    // 0x180835058: or rcx, rdx
    rcx = v15813;

    // 0x18083505b: imul rcx, r10
    rcx = v15664;

    // 0x18083506f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v10854;

    // 0x180835073: mov rsi, qword ptr [rbp - 0x150]
    rsi = v11282;

    // 0x18083507a: sub rdx, rsi
    rdx = v15857;

    // 0x18083507d: mov rax, qword ptr [rbp - 0x158]
    rax = v11269;

    // 0x180835084: sbb rcx, rax
    rcx = v15850;

    // 0x18083508f: add rdx, rsi
    rdx = v15859;

    // 0x1808350b4: mov rax, qword ptr [rbp - 0x48]
    rax = v13422;

    // 0x1808350bc: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v13908;

    // 0x1808350c3: sub rsi, rcx
    rsi = v15941;

    // 0x1808350d3: mov r9, qword ptr [rbp - 0x40]
    r9 = v13833;

    // 0x1808350db: sub r13, rcx
    r13 = v14494;

    // 0x1808350de: sub r13, rdx
    r13 = v15967;

    // 0x1808350ee: add rcx, qword ptr [rbp - 0xa8]
    rcx = v11111;

    // 0x1808350f5: add rcx, rdx
    rcx = v15993;

    // 0x180835105: mov r10, qword ptr [rbp - 0x28]
    r10 = v14463;

    // 0x18083510d: add rdx, rsi
    rdx = v16011;

    // 0x180835125: add rdx, qword ptr [rbp - 0x160]
    rdx = v11124;

    // 0x180835144: add rcx, rsi
    rcx = v16064;

    // 0x180835147: imul rcx, qword ptr [rbp - 0x50]
    rcx = v16066;

    // 0x180835161: sub rsi, r8
    rsi = v16078;

    // 0x180835171: imul r9, r11
    r9 = v16104;

    // 0x18083517f: sub rsi, rdi
    rsi = v16116;

    // 0x18083518f: imul r10, qword ptr [rbp - 0x18]
    r10 = v16146;

    // 0x1808351ac: add rcx, r8
    rcx = v16180;

    // 0x1808351b2: add rcx, rdi
    rcx = v16196;

    // 0x1808351b8: add rcx, r11
    rcx = v16212;

    // 0x1808351cb: mov r12, r15
    r12 = v15699;

    // 0x1808351d5: pop rbp
    rbp = v10827;

    // 0x1803b01b1: mov rsp, r12
    rsp = v16246;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v15136;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v15725;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v15425;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v15578;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v15570;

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
    zmm1 = 0x10;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v15831;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v16290;

    // 0x180185aa0: mov rbx, rcx
    rbx = v16288;

    // 0x180185aad: mov rdx, rcx
    rdx = v16288;

    // 0x180185ab0: imul rdx, rax
    rdx = t47;

    // 0x180185ab4: mov r15, rdx
    r15 = v16440;

    // 0x180185ab7: shr r15, 0x20
    r15 = t48;

    // 0x180185abb: mov rcx, rdx
    rcx = v16440;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t49;

    // 0x180185ac2: shr r15, cl
    r15 = t50;

    // 0x180185ac5: xor r15, rdx
    r15 = t51;

    // 0x180185ac8: imul r15, rax
    r15 = t52;

    // 0x180185acc: xor r15, rbx
    r15 = t53;

    // 0x180185ad9: imul rax, r15
    rax = t54;

    // 0x180185ae4: neg rax
    rax = t55;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t56;

    // 0x180185b00: neg rax
    rax = t57;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t58;

    // 0x180185b1c: neg rax
    rax = t59;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t60;

    // 0x180185b38: neg rax
    rax = t61;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t62;

    // 0x180185b57: xor r8, rbx
    r8 = t63;

    // 0x180185b5a: xor r8, rax
    r8 = t64;

    // 0x180185b67: imul rax, r15
    rax = t65;

    // 0x180185b72: sub r9, rax
    r9 = t66;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t67;
    *(uint8_t*)0x7fff001fee4e = t68;
    *(uint8_t*)0x7fff001fee4d = t69;
    *(uint8_t*)0x7fff001fee4c = t70;
    *(uint8_t*)0x7fff001fee4b = t71;
    *(uint8_t*)0x7fff001fee4a = t72;
    *(uint8_t*)0x7fff001fee49 = t73;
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
    *(uint8_t*)0x7fff001fee7f = t74;
    *(uint8_t*)0x7fff001fee7e = t75;
    *(uint8_t*)0x7fff001fee7d = t76;
    *(uint8_t*)0x7fff001fee7c = t77;
    *(uint8_t*)0x7fff001fee7b = t78;
    *(uint8_t*)0x7fff001fee7a = t79;
    *(uint8_t*)0x7fff001fee79 = t80;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t81;
    *(uint8_t*)0x7fff001fee26 = t82;
    *(uint8_t*)0x7fff001fee25 = t83;
    *(uint8_t*)0x7fff001fee24 = t84;
    *(uint8_t*)0x7fff001fee23 = t85;
    *(uint8_t*)0x7fff001fee22 = t86;
    *(uint8_t*)0x7fff001fee21 = t87;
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
    *(uint8_t*)0x7fff001feebf = t88;
    *(uint8_t*)0x7fff001feebe = t89;
    *(uint8_t*)0x7fff001feebd = t90;
    *(uint8_t*)0x7fff001feebc = t91;
    *(uint8_t*)0x7fff001feebb = t92;
    *(uint8_t*)0x7fff001feeba = t93;
    *(uint8_t*)0x7fff001feeb9 = t94;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t95;
    *(uint8_t*)0x7fff001feec6 = t96;
    *(uint8_t*)0x7fff001feec5 = t97;
    *(uint8_t*)0x7fff001feec4 = t98;
    *(uint8_t*)0x7fff001feec3 = t99;
    *(uint8_t*)0x7fff001feec2 = t100;
    *(uint8_t*)0x7fff001feec1 = t101;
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
    *(uint8_t*)0x7fff001feee7 = t102;
    *(uint8_t*)0x7fff001feee6 = t103;
    *(uint8_t*)0x7fff001feee5 = t104;
    *(uint8_t*)0x7fff001feee4 = t105;
    *(uint8_t*)0x7fff001feee3 = t106;
    *(uint8_t*)0x7fff001feee2 = t107;
    *(uint8_t*)0x7fff001feee1 = t108;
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
    *(uint8_t*)0x7fff001feeff = t109;
    *(uint8_t*)0x7fff001feefe = t110;
    *(uint8_t*)0x7fff001feefd = t111;
    *(uint8_t*)0x7fff001feefc = t112;
    *(uint8_t*)0x7fff001feefb = t113;
    *(uint8_t*)0x7fff001feefa = t114;
    *(uint8_t*)0x7fff001feef9 = t115;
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
    *(uint8_t*)0x7fff001fef0f = t116;
    *(uint8_t*)0x7fff001fef0e = t117;
    *(uint8_t*)0x7fff001fef0d = t118;
    *(uint8_t*)0x7fff001fef0c = t119;
    *(uint8_t*)0x7fff001fef0b = t120;
    *(uint8_t*)0x7fff001fef0a = t121;
    *(uint8_t*)0x7fff001fef09 = t122;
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
    *(uint8_t*)0x7fff001fef37 = t123;
    *(uint8_t*)0x7fff001fef36 = t124;
    *(uint8_t*)0x7fff001fef35 = t125;
    *(uint8_t*)0x7fff001fef34 = t126;
    *(uint8_t*)0x7fff001fef33 = t127;
    *(uint8_t*)0x7fff001fef32 = t128;
    *(uint8_t*)0x7fff001fef31 = t129;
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
    *(uint8_t*)0x7fff001fef67 = t130;
    *(uint8_t*)0x7fff001fef66 = t131;
    *(uint8_t*)0x7fff001fef65 = t132;
    *(uint8_t*)0x7fff001fef64 = t133;
    *(uint8_t*)0x7fff001fef63 = t134;
    *(uint8_t*)0x7fff001fef62 = t135;
    *(uint8_t*)0x7fff001fef61 = t136;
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
    *(uint8_t*)0x7fff001fef7f = t137;
    *(uint8_t*)0x7fff001fef7e = t138;
    *(uint8_t*)0x7fff001fef7d = t139;
    *(uint8_t*)0x7fff001fef7c = t140;
    *(uint8_t*)0x7fff001fef7b = t141;
    *(uint8_t*)0x7fff001fef7a = t142;
    *(uint8_t*)0x7fff001fef79 = t143;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t144;
    *(uint8_t*)0x7fff001fefbe = t145;
    *(uint8_t*)0x7fff001fefbd = t146;
    *(uint8_t*)0x7fff001fefbc = t147;
    *(uint8_t*)0x7fff001fefbb = t148;
    *(uint8_t*)0x7fff001fefba = t149;
    *(uint8_t*)0x7fff001fefb9 = t150;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803bd50a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180fbc5cb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180fbc5dc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180707c62: push rbp
    *(uint8_t*)0x7fff001fee37 = t144;
    *(uint8_t*)0x7fff001fee36 = t145;
    *(uint8_t*)0x7fff001fee35 = t146;
    *(uint8_t*)0x7fff001fee34 = t147;
    *(uint8_t*)0x7fff001fee33 = t148;
    *(uint8_t*)0x7fff001fee32 = t149;
    *(uint8_t*)0x7fff001fee31 = t150;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180707c7e: mov dword ptr [rbp - 8], edx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x180707c84: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x180707ca0: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v2840;

    // 0x180707ca9: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x180707cae: cmp edx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180707cc8: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v2911;

    // 0x180707ccc: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180707dff: cmp r10, rax
    *(bytes<0>*)<sym> = 0x6cf1bf5027992b72;

    // 0x180707e0d: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3290;

    // 0x180707e28: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3326;

    // 0x180707e38: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2f9fd008abc1edc1;

    // 0x180707e3e: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v3362;

    // 0x180707e51: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2f9fd008abc1edc2;

    // 0x180707e57: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3392;

    // 0x180707e64: mov dword ptr [rbp - 0x98], ebx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x180707e77: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3434;

    // 0x180707e81: mov dword ptr [rbp - 0x90], edx
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x180707e8c: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x8;

    // 0x180707ea6: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3515;

    // 0x180707eaa: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180707f4e: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v3731;

    // 0x180707f5a: mov dword ptr [rbp - 0x130], eax
    *(uint32_t*)0x7fff001fed00 = 0x1;

    // 0x180707f97: mov qword ptr [rbp - 0x108], r11
    *(uint64_t*)0x7fff001fed28 = v3720;

    // 0x180707fad: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v3846;

    // 0x180707fba: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v3864;

    // 0x180708006: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3952;

    // 0x180708015: mov dword ptr [rbp - 0x12c], ecx
    *(uint32_t*)0x7fff001fed04 = 0x1;

    // 0x180708020: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3983;

    // 0x180708037: mov qword ptr [rbp - 0xf0], r15
    *(uint64_t*)0x7fff001fed40 = v4023;

    // 0x180708048: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb2eaf7d829f016af;

    // 0x18070805b: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb2eaf7d829f016b0;

    // 0x180708061: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4069;

    // 0x180708074: mov dword ptr [rbp - 0x30], edx
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x180708083: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4111;

    // 0x180708089: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x18070808e: cmp r12d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807080a9: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4182;

    // 0x1807080ad: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18070814f: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v4392;

    // 0x18070815c: mov dword ptr [rbp - 0x128], eax
    *(uint32_t*)0x7fff001fed08 = 0x1;

    // 0x18070819f: mov qword ptr [rbp - 0x118], r11
    *(uint64_t*)0x7fff001fed18 = v4372;

    // 0x1807081b5: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v4509;

    // 0x1807081c2: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v4527;

    // 0x18070820f: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v4615;

    // 0x18070821e: mov dword ptr [rbp - 0x124], ecx
    *(uint32_t*)0x7fff001fed0c = 0x1;

    // 0x18070823a: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4646;

    // 0x180708270: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v2838;

    // 0x180708282: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4769;

    // 0x1807082e8: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v4875;

    // 0x180708310: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x80;
    *(uint8_t*)0x7fff001fecb2 = 0x2e;
    *(uint8_t*)0x7fff001fecb1 = 0xb6;
    *(uint64_t*)0x7fff001fecb0 = v4920;

    // 0x18070831e: mov qword ptr [rbp - 0xf8], r12
    *(uint64_t*)0x7fff001fed38 = v4947;

    // 0x180708339: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v4971;

    // 0x180708344: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4990;

    // 0x18070835c: cmp eax, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0x18;

    // 0x180708376: cmp edx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807083ba: cmp esi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807083d2: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18070840b: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v5130;

    // 0x180708423: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v5278;

    // 0x180708433: cmp r13d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x18;

    // 0x18070844a: cmp ecx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807084c8: cmp ecx, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807084dc: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180708524: cmp ecx, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = 0x1c;

    // 0x18070853b: cmp ebx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18070858c: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v5809;

    // 0x18070859d: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v5838;

    // 0x1807085ad: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v5855;

    // 0x1807085b7: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v5429;

    // 0x1807085cd: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v5909;

    // 0x1807085db: cmp eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x1c;

    // 0x1807085f3: cmp edx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180708645: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0xb0;
    *(uint8_t*)0x7fff001fecc6 = 0x5;
    *(uint8_t*)0x7fff001fecc5 = 0xa2;
    *(uint8_t*)0x7fff001fecc4 = 0x9f;
    *(uint8_t*)0x7fff001fecc3 = 0x78;
    *(uint8_t*)0x7fff001fecc2 = 0x3d;
    *(uint8_t*)0x7fff001fecc1 = 0x20;
    *(uint64_t*)0x7fff001fecc0 = v6064;

    // 0x180708650: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v6083;

    // 0x18070866c: cmp esi, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0x10;

    // 0x180708682: cmp edx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807086b3: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v6188;

    // 0x1807086bd: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v6224;

    // 0x1807086d1: cmp r11d, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807086e8: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18070873c: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v6408;

    // 0x18070874c: cmp eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x10;

    // 0x180708761: cmp esi, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807087b6: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0xd8;
    *(uint8_t*)0x7fff001fec66 = 0xfe;
    *(uint8_t*)0x7fff001fec65 = 0xf5;
    *(uint8_t*)0x7fff001fec64 = 0xb6;
    *(uint8_t*)0x7fff001fec63 = 0x57;
    *(uint8_t*)0x7fff001fec62 = 0x1a;
    *(uint8_t*)0x7fff001fec61 = 0xa5;
    *(uint64_t*)0x7fff001fec60 = v6573;

    // 0x1807087de: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v6615;

    // 0x18070881a: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x80;
    *(uint8_t*)0x7fff001feca2 = 0x2f;
    *(uint8_t*)0x7fff001feca1 = 0x3c;
    *(uint64_t*)0x7fff001feca0 = v6691;

    // 0x180708825: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v6710;

    // 0x180708838: cmp edx, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = 0x20;

    // 0x18070884e: cmp eax, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180708871: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6799;

    // 0x180708879: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t151;
    *(uint8_t*)0x7fff001fec96 = t152;
    *(uint8_t*)0x7fff001fec95 = t153;
    *(uint8_t*)0x7fff001fec94 = t154;
    *(uint8_t*)0x7fff001fec93 = t155;
    *(uint8_t*)0x7fff001fec92 = t156;
    *(uint8_t*)0x7fff001fec91 = t157;
    *(uint64_t*)0x7fff001fec90 = v6812;

    // 0x180708887: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t158;
    *(uint8_t*)0x7fff001fec8e = t159;
    *(uint8_t*)0x7fff001fec8d = t160;
    *(uint8_t*)0x7fff001fec8c = t161;
    *(uint8_t*)0x7fff001fec8b = t162;
    *(uint8_t*)0x7fff001fec8a = t163;
    *(uint8_t*)0x7fff001fec89 = t164;
    *(uint64_t*)0x7fff001fec88 = v6825;

    // 0x180708895: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t165;
    *(uint8_t*)0x7fff001fec86 = t166;
    *(uint8_t*)0x7fff001fec85 = t167;
    *(uint8_t*)0x7fff001fec84 = t168;
    *(uint8_t*)0x7fff001fec83 = t169;
    *(uint8_t*)0x7fff001fec82 = t170;
    *(uint8_t*)0x7fff001fec81 = t171;
    *(uint64_t*)0x7fff001fec80 = v6838;

    // 0x1807088a3: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t172;
    *(uint8_t*)0x7fff001fec9e = t173;
    *(uint8_t*)0x7fff001fec9d = t174;
    *(uint8_t*)0x7fff001fec9c = t175;
    *(uint8_t*)0x7fff001fec9b = t176;
    *(uint8_t*)0x7fff001fec9a = t177;
    *(uint8_t*)0x7fff001fec99 = t178;
    *(uint64_t*)0x7fff001fec98 = v6851;

    // 0x1807088b1: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v6864;

    // 0x1807088bf: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v6877;

    // 0x1807088cd: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v6890;

    // 0x1807088d8: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6903;

    // 0x1807088ea: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v6918;

    // 0x1807088f8: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v6931;

    // 0x180708906: mov qword ptr [rsi + rax], rcx
    *(uint8_t*)0x7fff001fece7 = t179;
    *(uint8_t*)0x7fff001fece6 = t180;
    *(uint8_t*)0x7fff001fece5 = t181;
    *(uint8_t*)0x7fff001fece4 = t182;
    *(uint8_t*)0x7fff001fece3 = t183;
    *(uint8_t*)0x7fff001fece2 = t184;
    *(uint8_t*)0x7fff001fece1 = t185;
    *(uint64_t*)0x7fff001fece0 = v6916;

    // 0x180708956: cmp eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x28;

    // 0x180708969: cmp edi, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807089a6: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7169;

    // 0x1807089bb: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0xe7;
    *(uint8_t*)0x7fff001fec7e = 0x8f;
    *(uint8_t*)0x7fff001fec7d = 0xd9;
    *(uint8_t*)0x7fff001fec7c = 0x71;
    *(uint8_t*)0x7fff001fec7b = 0xce;
    *(uint8_t*)0x7fff001fec7a = 0xe8;
    *(uint8_t*)0x7fff001fec79 = 0x4b;
    *(uint64_t*)0x7fff001fec78 = v7192;

    // 0x1807089d1: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v7219;

    // 0x1807089dc: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v7238;

    // 0x180708a11: mov qword ptr [rbp - 0xf0], r11
    *(uint64_t*)0x7fff001fed40 = v7307;

    // 0x180708a53: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7387;

    // 0x180708a5a: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v7406;

    // 0x180708a76: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001fece0 = v7427;

    // 0x180708bd4: cmp r15, rax
    *(bytes<0>*)<sym> = 0x6e45311ab7ffbfd3;

    // 0x180708c09: mov qword ptr [rbp - 0x120], r10
    *(uint64_t*)0x7fff001fed10 = v7874;

    // 0x180708c21: mov qword ptr [rbp - 0x108], r14
    *(uint64_t*)0x7fff001fed28 = v7903;

    // 0x180708c36: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7931;

    // 0x180708cc6: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v8103;

    // 0x180708cdd: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4e968aca32616d8a;

    // 0x180708ce5: mov dword ptr [rbp - 0xd0], ecx
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x180708d2f: cmp r10, rax
    *(bytes<0>*)<sym> = 0x74eacbe34d298740;

    // 0x180708d4e: mov dword ptr [rbp - 0xc8], edx
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x180708d8a: mov dword ptr [rcx + rax], r9d
    *(uint32_t*)0x7fff001fece0 = 0x3;

    // 0x180708da3: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fec1f = 0xb0;
    *(uint8_t*)0x7fff001fec1e = 0x5;
    *(uint8_t*)0x7fff001fec1d = 0xa2;
    *(uint8_t*)0x7fff001fec1c = 0x9f;
    *(uint8_t*)0x7fff001fec1b = 0x78;
    *(uint8_t*)0x7fff001fec1a = 0x3d;
    *(uint8_t*)0x7fff001fec19 = 0x20;
    *(uint64_t*)0x7fff001fec18 = v8322;

    // 0x180708dbb: cmp r15, rax
    *(bytes<0>*)<sym> = 0x17973877c3e270e0;

    // 0x180708dc6: mov dword ptr [rbp - 0xe0], ecx
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x180708dd7: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v8385;

    // 0x180708e64: mov qword ptr [rbp - 0x118], r10
    *(uint64_t*)0x7fff001fed18 = v8554;

    // 0x180708e82: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v8485;

    // 0x180708e99: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v8620;

    // 0x180708ea1: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v8633;

    // 0x180708f2d: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v8807;

    // 0x180708f44: cmp r8, rax
    *(bytes<0>*)<sym> = 0x42c7401118466e4c;

    // 0x180708f4b: mov dword ptr [rbp - 0xd8], esi
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x180708f96: mov qword ptr [r15 + rax], rcx
    *(uint64_t*)0x7fff001fece0 = v8910;

    // 0x180708fb6: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x1600429570fc07da;

    // 0x180708fce: mov dword ptr [rbp - 0xc0], ecx
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x18070900e: movups xmmword ptr [rax + rcx], xmm1
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x180709026: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc2897339b007178a;

    // 0x180709031: mov dword ptr [rbp - 0xe8], ecx
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1807090af: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v9110;

    // 0x1807090ba: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v9269;

    // 0x1807090f9: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v9326;

    // 0x180709109: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v9307;

    // 0x180709208: mov qword ptr [r13], rdi
    *(uint64_t*)0x7fff001fee40 = v9638;

    // 0x18070920c: mov qword ptr [r13 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t186;
    *(uint8_t*)0x7fff001feebe = t187;
    *(uint8_t*)0x7fff001feebd = t188;
    *(uint8_t*)0x7fff001feebc = t189;
    *(uint8_t*)0x7fff001feebb = t190;
    *(uint8_t*)0x7fff001feeba = t191;
    *(uint8_t*)0x7fff001feeb9 = t192;
    *(uint64_t*)0x7fff001feeb8 = v9388;

    // 0x180709210: mov qword ptr [r13 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t193;
    *(uint8_t*)0x7fff001feec6 = t194;
    *(uint8_t*)0x7fff001feec5 = t195;
    *(uint8_t*)0x7fff001feec4 = t196;
    *(uint8_t*)0x7fff001feec3 = t197;
    *(uint8_t*)0x7fff001feec2 = t198;
    *(uint8_t*)0x7fff001feec1 = t199;
    *(uint64_t*)0x7fff001feec0 = v9557;

    // 0x180709234: mov qword ptr [r13 + 0xb8], rcx
    *(uint64_t*)0x7fff001feef8 = v9718;

    // 0x1807092b1: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v9846;

    // 0x1807093be: mov qword ptr [r12 + 0x148], r8
    *(uint64_t*)0x7fff001fef88 = v9959;

    // 0x1807093cc: mov qword ptr [r12 + 0x140], rdi
    *(uint64_t*)0x7fff001fef80 = v9951;

    // 0x1807093da: mov qword ptr [r12 + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v10234;

    // 0x1807093e2: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v10226;

    // 0x180709490: mov qword ptr [r12 + 0x170], rdi
    *(uint64_t*)0x7fff001fefb0 = v10412;

    // 0x180709498: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v10461;

    // 0x1807094a0: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v10453;

    // 0x180709500: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v10588;

    // 0x180834016: push rbp
    *(uint8_t*)0x7fff001fee37 = t200;
    *(uint8_t*)0x7fff001fee36 = t201;
    *(uint8_t*)0x7fff001fee35 = t202;
    *(uint8_t*)0x7fff001fee34 = t203;
    *(uint8_t*)0x7fff001fee33 = t204;
    *(uint8_t*)0x7fff001fee32 = t205;
    *(uint8_t*)0x7fff001fee31 = t206;
    *(uint64_t*)0x7fff001fee30 = v10827;

    // 0x180834033: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10854;

    // 0x180834048: cmp rcx, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x180834069: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xc2df979dc9da0105;

    // 0x18083406c: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18083407c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xc2df979dc9da0106;

    // 0x18083409e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v10972;

    // 0x1808340d7: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t207;
    *(uint8_t*)0x7fff001fed16 = t208;
    *(uint8_t*)0x7fff001fed15 = t209;
    *(uint8_t*)0x7fff001fed14 = t210;
    *(uint8_t*)0x7fff001fed13 = t211;
    *(uint8_t*)0x7fff001fed12 = t212;
    *(uint8_t*)0x7fff001fed11 = t213;
    *(uint64_t*)0x7fff001fed10 = v11037;

    // 0x1808340ee: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x88a07945e6525e3d;

    // 0x1808340f4: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11077;

    // 0x180834107: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x88a07945e6525e3e;

    // 0x18083411a: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x9d;
    *(uint8_t*)0x7fff001fed8e = 0x52;
    *(uint8_t*)0x7fff001fed8d = 0x91;
    *(uint8_t*)0x7fff001fed8c = 0xe5;
    *(uint8_t*)0x7fff001fed8b = 0x43;
    *(uint8_t*)0x7fff001fed8a = 0x5a;
    *(uint8_t*)0x7fff001fed89 = 0x6d;
    *(uint64_t*)0x7fff001fed88 = v11111;

    // 0x180834126: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x7f;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xb6;
    *(uint64_t*)0x7fff001fecd0 = v11124;

    // 0x180834132: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t214;
    *(uint8_t*)0x7fff001fed1e = t215;
    *(uint8_t*)0x7fff001fed1d = t216;
    *(uint8_t*)0x7fff001fed1c = t217;
    *(uint8_t*)0x7fff001fed1b = t218;
    *(uint8_t*)0x7fff001fed1a = t219;
    *(uint8_t*)0x7fff001fed19 = t220;
    *(uint64_t*)0x7fff001fed18 = v11137;

    // 0x180834141: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t221;
    *(uint8_t*)0x7fff001fed0e = t222;
    *(uint8_t*)0x7fff001fed0d = t223;
    *(uint8_t*)0x7fff001fed0c = t224;
    *(uint8_t*)0x7fff001fed0b = t225;
    *(uint8_t*)0x7fff001fed0a = t226;
    *(uint8_t*)0x7fff001fed09 = t227;
    *(uint64_t*)0x7fff001fed08 = v11150;

    // 0x180834150: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t228;
    *(uint8_t*)0x7fff001fee26 = t229;
    *(uint8_t*)0x7fff001fee25 = t230;
    *(uint8_t*)0x7fff001fee24 = t231;
    *(uint8_t*)0x7fff001fee23 = t232;
    *(uint8_t*)0x7fff001fee22 = t233;
    *(uint8_t*)0x7fff001fee21 = t234;
    *(uint64_t*)0x7fff001fee20 = v11163;

    // 0x18083415c: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v11176;

    // 0x180834168: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t235;
    *(uint8_t*)0x7fff001fed06 = t236;
    *(uint8_t*)0x7fff001fed05 = t237;
    *(uint8_t*)0x7fff001fed04 = t238;
    *(uint8_t*)0x7fff001fed03 = t239;
    *(uint8_t*)0x7fff001fed02 = t240;
    *(uint8_t*)0x7fff001fed01 = t241;
    *(uint64_t*)0x7fff001fed00 = v11189;

    // 0x180834177: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t242;
    *(uint8_t*)0x7fff001fedce = t243;
    *(uint8_t*)0x7fff001fedcd = t244;
    *(uint8_t*)0x7fff001fedcc = t245;
    *(uint8_t*)0x7fff001fedcb = t246;
    *(uint8_t*)0x7fff001fedca = t247;
    *(uint8_t*)0x7fff001fedc9 = t248;
    *(uint64_t*)0x7fff001fedc8 = v11202;

    // 0x180834183: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v11215;

    // 0x180834192: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v11228;

    // 0x1808341a1: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v11241;

    // 0x1808341ad: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v11254;

    // 0x1808341c1: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v11269;

    // 0x1808341d0: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v11282;

    // 0x1808341db: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xa0;
    *(uint8_t*)0x7fff001fed9e = 0xa5;
    *(uint8_t*)0x7fff001fed9d = 0xa5;
    *(uint8_t*)0x7fff001fed9c = 0x57;
    *(uint8_t*)0x7fff001fed9b = 0xf1;
    *(uint8_t*)0x7fff001fed9a = 0x57;
    *(uint8_t*)0x7fff001fed99 = 0xb9;
    *(uint64_t*)0x7fff001fed98 = v11295;

    // 0x1808341ff: cmp rsi, rbx
    *(bytes<0>*)<sym> = 0xd956db90afd0018;

    // 0x180834249: mov qword ptr [r11 + rbx], r14
    *(uint64_t*)0x7fff001fedb0 = v11400;

    // 0x180834280: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v10186;

    // 0x180834293: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x8;

    // 0x1808342ab: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808342ea: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11267;

    // 0x18083431c: mov qword ptr [rbx + r15], r11
    *(uint64_t*)0x7fff001fedb0 = v11693;

    // 0x1808343ab: mov qword ptr [r11 + rax], rbx
    *(uint64_t*)0x7fff001fedb0 = v11845;

    // 0x180834444: mov qword ptr [r11 + rax], rcx
    *(uint8_t*)0x7fff001fedb7 = t249;
    *(uint8_t*)0x7fff001fedb6 = t250;
    *(uint8_t*)0x7fff001fedb5 = t251;
    *(uint8_t*)0x7fff001fedb4 = t252;
    *(uint8_t*)0x7fff001fedb3 = t253;
    *(uint8_t*)0x7fff001fedb2 = t254;
    *(uint8_t*)0x7fff001fedb1 = t255;
    *(uint64_t*)0x7fff001fedb0 = v12013;

    // 0x180834471: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x36;
    *(uint8_t*)0x7fff001fed26 = 0x62;
    *(uint8_t*)0x7fff001fed25 = 0xd0;
    *(uint8_t*)0x7fff001fed24 = 0xf6;
    *(uint8_t*)0x7fff001fed23 = 0xc2;
    *(uint8_t*)0x7fff001fed22 = 0x56;
    *(uint8_t*)0x7fff001fed21 = 0x3a;
    *(uint64_t*)0x7fff001fed20 = v12095;

    // 0x180834478: movups xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x180834511: mov qword ptr [rax + rcx], rdi
    *(uint64_t*)0x7fff001fedb0 = v12261;

    // 0x180834536: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v11917;

    // 0x180834581: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xfe;
    *(uint8_t*)0x7fff001fed36 = 0xaa;
    *(uint8_t*)0x7fff001fed35 = 0xa0;
    *(uint8_t*)0x7fff001fed34 = 0x30;
    *(uint8_t*)0x7fff001fed33 = 0x81;
    *(uint8_t*)0x7fff001fed32 = 0x16;
    *(uint8_t*)0x7fff001fed31 = 0x16;
    *(uint64_t*)0x7fff001fed30 = v12393;

    // 0x18083463e: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v12633;

    // 0x180834651: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v12011;

    // 0x180834669: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xe1;
    *(uint8_t*)0x7fff001fed2e = 0xab;
    *(uint8_t*)0x7fff001fed2d = 0x92;
    *(uint8_t*)0x7fff001fed2c = 0x8e;
    *(uint8_t*)0x7fff001fed2b = 0x20;
    *(uint8_t*)0x7fff001fed2a = 0xf4;
    *(uint8_t*)0x7fff001fed29 = 0x58;
    *(uint64_t*)0x7fff001fed28 = v12691;

    // 0x18083467b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v12720;

    // 0x18083468f: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v12753;

    // 0x1808346ab: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x4c;
    *(uint8_t*)0x7fff001fed82 = 0x24;
    *(uint8_t*)0x7fff001fed81 = 0x1e;
    *(uint64_t*)0x7fff001fed80 = v12796;

    // 0x1808346c7: cmp esi, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808346e5: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18083470c: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v12923;

    // 0x180834721: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v11355;

    // 0x180834733: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v12980;

    // 0x18083473d: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v12999;

    // 0x180834744: mov qword ptr [rdi + rdx], rax
    *(uint8_t*)0x7fff001fedb7 = 0x88;
    *(uint8_t*)0x7fff001fedb6 = 0xac;
    *(uint8_t*)0x7fff001fedb5 = 0xf3;
    *(uint8_t*)0x7fff001fedb4 = 0x1b;
    *(uint64_t*)0x7fff001fedb0 = v12710;

    // 0x180834838: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0xa;
    *(uint8_t*)0x7fff001fed46 = 0x95;
    *(uint8_t*)0x7fff001fed45 = 0x74;
    *(uint8_t*)0x7fff001fed44 = 0x5;
    *(uint8_t*)0x7fff001fed43 = 0xe8;
    *(uint8_t*)0x7fff001fed42 = 0x33;
    *(uint8_t*)0x7fff001fed41 = 0x9e;
    *(uint64_t*)0x7fff001fed40 = v13302;

    // 0x180834892: cmp r12, rax
    *(bytes<0>*)<sym> = 0x110eee247b347107;

    // 0x1808348a3: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v13422;

    // 0x1808348c9: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0xf4;
    *(uint8_t*)0x7fff001fedde = 0x1;
    *(uint8_t*)0x7fff001feddd = 0xdd;
    *(uint8_t*)0x7fff001feddc = 0xd9;
    *(uint8_t*)0x7fff001feddb = 0xaa;
    *(uint8_t*)0x7fff001fedda = 0x97;
    *(uint8_t*)0x7fff001fedd9 = 0xb3;
    *(uint64_t*)0x7fff001fedd8 = v12751;

    // 0x180834950: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x60;
    *(uint8_t*)0x7fff001fed4e = 0x1a;
    *(uint8_t*)0x7fff001fed4d = 0x45;
    *(uint8_t*)0x7fff001fed4c = 0x9b;
    *(uint8_t*)0x7fff001fed4b = 0x43;
    *(uint8_t*)0x7fff001fed4a = 0xe9;
    *(uint8_t*)0x7fff001fed49 = 0x14;
    *(uint64_t*)0x7fff001fed48 = v13627;

    // 0x18083496e: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x94;
    *(uint8_t*)0x7fff001fed56 = 0x2d;
    *(uint8_t*)0x7fff001fed55 = 0x53;
    *(uint8_t*)0x7fff001fed54 = 0xf6;
    *(uint8_t*)0x7fff001fed53 = 0x8b;
    *(uint8_t*)0x7fff001fed52 = 0xbd;
    *(uint8_t*)0x7fff001fed51 = 0xf3;
    *(uint64_t*)0x7fff001fed50 = v13667;

    // 0x180834992: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v13710;

    // 0x1808349e6: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x23;
    *(uint8_t*)0x7fff001fed66 = 0x50;
    *(uint8_t*)0x7fff001fed65 = 0x32;
    *(uint8_t*)0x7fff001fed64 = 0x19;
    *(uint8_t*)0x7fff001fed63 = 0x21;
    *(uint8_t*)0x7fff001fed62 = 0xbe;
    *(uint8_t*)0x7fff001fed61 = 0x40;
    *(uint64_t*)0x7fff001fed60 = v13809;

    // 0x1808349fe: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v13833;

    // 0x180834a34: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x35;
    *(uint8_t*)0x7fff001fed5e = 0xda;
    *(uint8_t*)0x7fff001fed5d = 0x38;
    *(uint8_t*)0x7fff001fed5c = 0x31;
    *(uint8_t*)0x7fff001fed5b = 0x32;
    *(uint8_t*)0x7fff001fed5a = 0x17;
    *(uint8_t*)0x7fff001fed59 = 0xe4;
    *(uint64_t*)0x7fff001fed58 = v13908;

    // 0x180834acf: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x6;

    // 0x180834aee: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v13966;

    // 0x180834af5: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v14148;

    // 0x180834afd: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v14161;

    // 0x180834b11: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xf42bb8a8435f5e42;

    // 0x180834b56: mov dword ptr [r15 + rcx], ebx
    *(uint8_t*)0x7fff001fedb3 = 0xfd;
    *(uint8_t*)0x7fff001fedb2 = 0x29;
    *(uint8_t*)0x7fff001fedb1 = 0xc8;
    *(uint32_t*)0x7fff001fedb0 = 0xfd29c804;

    // 0x180834b73: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x9b233dbe63409fbd;

    // 0x180834bc2: movups xmmword ptr [rcx + rdx], xmm1
    *(uint8_t*)0x7fff001ff23f = 0x0;
    *(uint8_t*)0x7fff001ff23e = 0x0;
    *(uint8_t*)0x7fff001ff23d = 0x0;
    *(uint8_t*)0x7fff001ff23c = 0x0;
    *(uint8_t*)0x7fff001ff23b = 0x0;
    *(uint8_t*)0x7fff001ff23a = 0x0;
    *(uint8_t*)0x7fff001ff239 = 0x0;
    *(uint8_t*)0x7fff001ff238 = 0x0;
    *(uint8_t*)0x7fff001ff237 = 0x0;
    *(uint8_t*)0x7fff001ff236 = 0x0;
    *(uint8_t*)0x7fff001ff235 = 0x0;
    *(uint8_t*)0x7fff001ff234 = 0x0;
    *(uint8_t*)0x7fff001ff233 = 0x0;
    *(uint8_t*)0x7fff001ff232 = 0x0;
    *(uint8_t*)0x7fff001ff231 = 0x0;
    *(uint128_t*)0x7fff001ff230 = 0x10;

    // 0x180834bda: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xdc75dc3250802bc7;

    // 0x180834c18: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v14463;

    // 0x180834d21: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v14782;

    // 0x180834d72: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x70e3c9e439a3e668;

    // 0x180834ded: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v14902;

    // 0x180834df8: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x54;
    *(uint8_t*)0x7fff001fee06 = 0xd;
    *(uint8_t*)0x7fff001fee05 = 0x25;
    *(uint8_t*)0x7fff001fee04 = 0x11;
    *(uint8_t*)0x7fff001fee03 = 0x95;
    *(uint8_t*)0x7fff001fee02 = 0x7f;
    *(uint8_t*)0x7fff001fee01 = 0xc9;
    *(uint64_t*)0x7fff001fee00 = v15051;

    // 0x180834e00: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v15070;

    // 0x180834e7d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t256;
    *(uint8_t*)0x7fff001fedce = t257;
    *(uint8_t*)0x7fff001fedcd = t258;
    *(uint8_t*)0x7fff001fedcc = t259;
    *(uint8_t*)0x7fff001fedcb = t260;
    *(uint8_t*)0x7fff001fedca = t261;
    *(uint8_t*)0x7fff001fedc9 = t262;
    *(uint64_t*)0x7fff001fedc8 = v15249;

    // 0x180835011: mov qword ptr [r15], r14
    *(uint8_t*)0x7fff001fee47 = 0x54;
    *(uint8_t*)0x7fff001fee46 = 0xd;
    *(uint8_t*)0x7fff001fee45 = 0x25;
    *(uint8_t*)0x7fff001fee44 = 0x11;
    *(uint8_t*)0x7fff001fee43 = 0x95;
    *(uint8_t*)0x7fff001fee42 = 0x7f;
    *(uint8_t*)0x7fff001fee41 = 0xc9;
    *(uint64_t*)0x7fff001fee40 = v15701;

    // 0x180835014: mov qword ptr [r15 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t263;
    *(uint8_t*)0x7fff001fee7e = t264;
    *(uint8_t*)0x7fff001fee7d = t265;
    *(uint8_t*)0x7fff001fee7c = t266;
    *(uint8_t*)0x7fff001fee7b = t267;
    *(uint8_t*)0x7fff001fee7a = t268;
    *(uint8_t*)0x7fff001fee79 = t269;
    *(uint64_t*)0x7fff001fee78 = v15136;

    // 0x18083501c: mov qword ptr [r15 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t270;
    *(uint8_t*)0x7fff001feebe = t271;
    *(uint8_t*)0x7fff001feebd = t272;
    *(uint8_t*)0x7fff001feebc = t273;
    *(uint8_t*)0x7fff001feebb = t274;
    *(uint8_t*)0x7fff001feeba = t275;
    *(uint8_t*)0x7fff001feeb9 = t276;
    *(uint64_t*)0x7fff001feeb8 = v15725;

    // 0x180835020: mov qword ptr [r15 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t277;
    *(uint8_t*)0x7fff001feec6 = t278;
    *(uint8_t*)0x7fff001feec5 = t279;
    *(uint8_t*)0x7fff001feec4 = t280;
    *(uint8_t*)0x7fff001feec3 = t281;
    *(uint8_t*)0x7fff001feec2 = t282;
    *(uint8_t*)0x7fff001feec1 = t283;
    *(uint64_t*)0x7fff001feec0 = v15425;

    // 0x180835027: mov qword ptr [r15 + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v15578;

    // 0x18083502e: mov qword ptr [r15 + 0xc8], r12
    *(uint8_t*)0x7fff001fef0f = t284;
    *(uint8_t*)0x7fff001fef0e = t285;
    *(uint8_t*)0x7fff001fef0d = t286;
    *(uint8_t*)0x7fff001fef0c = t287;
    *(uint8_t*)0x7fff001fef0b = t288;
    *(uint8_t*)0x7fff001fef0a = t289;
    *(uint8_t*)0x7fff001fef09 = t290;
    *(uint64_t*)0x7fff001fef08 = v15570;

    // 0x180835035: mov qword ptr [r15 + 0x148], r9
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v15644;

    // 0x18083503c: mov qword ptr [r15 + 0x140], r11
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v15642;

    // 0x180835066: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v15831;

    // 0x180835095: mov qword ptr [r15 + 0x188], rcx
    *(uint64_t*)0x7fff001fefc8 = v15895;

    // 0x18083509c: mov qword ptr [r15 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v15887;

    // 0x180835110: mov qword ptr [r15 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v16025;

    // 0x1803b01b4: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x1;
    *(uint64_t*)0x7fff001fee38 = 0x1803b01b9;

    // 0x1803b01c1: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x1;
    *(uint64_t*)0x7fff001feff8 = 0x1803b01c6;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t291;
    *(uint8_t*)0x7fff001feff6 = t292;
    *(uint8_t*)0x7fff001feff5 = t293;
    *(uint8_t*)0x7fff001feff4 = t294;
    *(uint8_t*)0x7fff001feff3 = t295;
    *(uint8_t*)0x7fff001feff2 = t296;
    *(uint8_t*)0x7fff001feff1 = t297;
    *(uint64_t*)0x7fff001feff0 = v16296;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v16300;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v16310;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t298;
    *(uint8_t*)0x7fff001fefde = t299;
    *(uint8_t*)0x7fff001fefdd = t300;
    *(uint8_t*)0x7fff001fefdc = t301;
    *(uint8_t*)0x7fff001fefdb = t302;
    *(uint8_t*)0x7fff001fefda = t303;
    *(uint8_t*)0x7fff001fefd9 = t304;
    *(uint64_t*)0x7fff001fefd8 = v16316;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t305;
    *(uint8_t*)0x7fff001fefd6 = t306;
    *(uint8_t*)0x7fff001fefd5 = t307;
    *(uint8_t*)0x7fff001fefd4 = t308;
    *(uint8_t*)0x7fff001fefd3 = t309;
    *(uint8_t*)0x7fff001fefd2 = t310;
    *(uint8_t*)0x7fff001fefd1 = t311;
    *(uint64_t*)0x7fff001fefd0 = v16274;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t312;
    *(uint8_t*)0x7fff001fefce = t313;
    *(uint8_t*)0x7fff001fefcd = t314;
    *(uint8_t*)0x7fff001fefcc = t315;
    *(uint8_t*)0x7fff001fefcb = t316;
    *(uint8_t*)0x7fff001fefca = t317;
    *(uint8_t*)0x7fff001fefc9 = t318;
    *(uint64_t*)0x7fff001fefc8 = v16308;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t319;
    *(uint8_t*)0x0 = t319;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t320;
    *(uint8_t*)0x0 = t320;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t321;
    *(uint8_t*)0x0 = t321;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t322;
    *(uint8_t*)0x0 = t322;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t323;
    *(uint8_t*)0x0 = t323;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t324;
    *(uint8_t*)0x0 = t324;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t325;
    *(uint8_t*)0x0 = t325;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t326;
    *(uint8_t*)0x0 = t326;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t327;
    *(uint8_t*)0x0 = t327;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t328;
    *(uint8_t*)0x0 = t328;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t329;
    *(uint8_t*)0x0 = t329;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t330;
    *(uint8_t*)0x0 = t330;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t331;
    *(uint8_t*)0x0 = t331;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t332;
    *(uint8_t*)0x0 = t332;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t333;
    *(uint8_t*)0x0 = t333;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t334;
    *(uint8_t*)0x0 = t334;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t335;
    *(uint8_t*)0x0 = t335;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t336;
    *(uint8_t*)0x0 = t336;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t337;
    *(uint8_t*)0x0 = t337;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t338;
    *(uint8_t*)0x0 = t338;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t339;
    *(uint8_t*)0x0 = t339;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t340;
    *(uint8_t*)0x0 = t340;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t341;
    *(uint8_t*)0x0 = t341;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t342;
    *(uint8_t*)0x0 = t342;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t343;
    *(uint8_t*)0x0 = t343;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t344;
    *(uint8_t*)0x0 = t344;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t345;
    *(uint8_t*)0x0 = t345;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t346;
    *(uint8_t*)0x0 = t346;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t347;
    *(uint8_t*)0x0 = t347;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t348;
    *(uint8_t*)0x0 = t348;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t349;
    *(uint8_t*)0x0 = t349;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t350;
    *(uint8_t*)0x0 = t350;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t351;
    *(uint8_t*)0x0 = t351;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t352;
    *(uint8_t*)0x0 = t352;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t353;
    *(uint8_t*)0x0 = t353;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t354;
    *(uint8_t*)0x0 = t354;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t355;
    *(uint8_t*)0x0 = t355;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t356;
    *(uint8_t*)0x0 = t356;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t357;
    *(uint8_t*)0x0 = t357;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t358;
    *(uint8_t*)0x0 = t358;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t359;
    *(uint8_t*)0x0 = t359;
```
