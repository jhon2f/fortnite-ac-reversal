# Devirtualized pseudocode — chain bdll_1803d47a7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d47a7` |
| seed | `0x6e9d3f5805659dc9` |
| insns_emulated | `942` |
| expected_insns | `850` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 830 |
| raw mem_writes | 1176 |
| stmts after lifting | 2006 |
| constant-only writes before fold | 1251 |
| constant-only writes after fold  | 1251 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 617 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0xc59ada76e29b406c
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2794 - v2811)
    t2 = (v4286 + v4267)
    t3 = (v4307 + v4267)
    t4 = (v4388 + v4369)
    t5 = (v4773 - v4504)
    t6 = (v4502 - v4504)
    t7 = (v5205 + v5187)
    t8 = (v5231 + v5223)
    t9 = (v5261 - v5263)
   t10 = (v5305 - v5292)
   t11 = -(v5330)
   t12 = (v5368 - v5263)
   t13 = (v5370 + v4754)
   t14 = (v5860 - v5862)
   t15 = (v5888 - v5880)
   t16 = (v5864 - v5906)
   t17 = (v6129 - v5898)
   t18 = -(v5898)
   t19 = (v5898 + v5902)
   t20 = (v6131 - v5902)
   t21 = (v6139 - v5902)
   t22 = (v6147 + v6165)
   t23 = (v5914 - v6165)
   t24 = (v6157 - v6165)
   t25 = (v6215 + v6199)
   t26 = (v6302 + v6300)
   t27 = (v6322 + v6300)
   t28 = (v6346 - v6340)
   t29 = (v6362 - v6340)
   t30 = (v6330 - v6340)
   t31 = (v6386 + v6340)
   t32 = (v6370 - v6402)
   t33 = (v6378 - v6402)
   t34 = (v6394 + v6402)
   t35 = (v6442 + v6450)
   t36 = (v6494 - v6532)
   t37 = (v6584 - v6578)
   t38 = (v6500 + v4437)
   t39 = (v6550 - v6727)
   t40 = (v6733 + v6741)
   t41 = (v6751 - v5330)
   t42 = (v6753 - v6765)
   t43 = (v6792 - v6765)
   t44 = (v6727 + v6644)
   t45 = -(v6857)
   t46 = (v6849 + v6857)
   t47 = (v6869 + v6877)
   t48 = (v6900 + v5292)
   t49 = (v6902 + v6765)
   t50 = (v6816 + v6918)
   t51 = (v6945 + v6947)
   t52 = (v6949 + v4267)
   t53 = (v6274 - v6967)
   t54 = (v6957 - v6967)
   t55 = (v6983 - v6979)
   t56 = (v6967 + v6292)
   t57 = (v7003 + v6979)
   t58 = (v7011 + v6999)
   t59 = (v7285 * v7283)
   t60 = (v7291 >> 0x20)
   t61 = (v7300 >> 0x3c)
   t62 = (v7293 >> (zext<64>(extract<7:0>(v7302)) & 0x3f))
   t63 = (v7309 ^ v7287)
   t64 = (v7316 * v7283)
   t65 = (v7323 ^ v7281)
   t66 = (v7334 * v7327)
   t67 = (v7340 ^ v7336)
   t68 = (v7327 * v7357)
   t69 = (v7363 ^ v7359)
   t70 = (v7382 * v7279)
   t71 = extract<127:64>((zext<?>(v7382) * 0x4a5beb6c))
   t72 = extract<63:0>(bvudiv(concat(v7385, v7384), zext<?>(v7171)))
   t73 = extract<63:0>(bvurem(concat(v7385, v7384), zext<?>(v7171)))
   t74 = extract<63:56>(v2059)
   t75 = extract<55:48>(v2059)
   t76 = extract<47:40>(v2059)
   t77 = extract<39:32>(v2059)
   t78 = extract<31:24>(v2059)
   t79 = extract<23:16>(v2059)
   t80 = extract<15:8>(v2059)
   t81 = extract<63:56>(v2050)
   t82 = extract<55:48>(v2050)
   t83 = extract<47:40>(v2050)
   t84 = extract<39:32>(v2050)
   t85 = extract<31:24>(v2050)
   t86 = extract<23:16>(v2050)
   t87 = extract<15:8>(v2050)
   t88 = extract<63:56>(v2056)
   t89 = extract<55:48>(v2056)
   t90 = extract<47:40>(v2056)
   t91 = extract<39:32>(v2056)
   t92 = extract<31:24>(v2056)
   t93 = extract<23:16>(v2056)
   t94 = extract<15:8>(v2056)
   t95 = extract<63:56>(v2048)
   t96 = extract<55:48>(v2048)
   t97 = extract<47:40>(v2048)
   t98 = extract<39:32>(v2048)
   t99 = extract<31:24>(v2048)
  t100 = extract<23:16>(v2048)
  t101 = extract<15:8>(v2048)
  t102 = extract<63:56>(v2049)
  t103 = extract<55:48>(v2049)
  t104 = extract<47:40>(v2049)
  t105 = extract<39:32>(v2049)
  t106 = extract<31:24>(v2049)
  t107 = extract<23:16>(v2049)
  t108 = extract<15:8>(v2049)
  t109 = extract<63:56>(v2055)
  t110 = extract<55:48>(v2055)
  t111 = extract<47:40>(v2055)
  t112 = extract<39:32>(v2055)
  t113 = extract<31:24>(v2055)
  t114 = extract<23:16>(v2055)
  t115 = extract<15:8>(v2055)
  t116 = extract<63:56>(v2054)
  t117 = extract<55:48>(v2054)
  t118 = extract<47:40>(v2054)
  t119 = extract<39:32>(v2054)
  t120 = extract<31:24>(v2054)
  t121 = extract<23:16>(v2054)
  t122 = extract<15:8>(v2054)
  t123 = extract<63:56>(v2051)
  t124 = extract<55:48>(v2051)
  t125 = extract<47:40>(v2051)
  t126 = extract<39:32>(v2051)
  t127 = extract<31:24>(v2051)
  t128 = extract<23:16>(v2051)
  t129 = extract<15:8>(v2051)
  t130 = extract<63:56>(v2247)
  t131 = extract<55:48>(v2247)
  t132 = extract<47:40>(v2247)
  t133 = extract<39:32>(v2247)
  t134 = extract<31:24>(v2247)
  t135 = extract<23:16>(v2247)
  t136 = extract<15:8>(v2247)
  t137 = extract<63:56>(v2058)
  t138 = extract<55:48>(v2058)
  t139 = extract<47:40>(v2058)
  t140 = extract<39:32>(v2058)
  t141 = extract<31:24>(v2058)
  t142 = extract<23:16>(v2058)
  t143 = extract<15:8>(v2058)
  t144 = extract<63:56>(v2053)
  t145 = extract<55:48>(v2053)
  t146 = extract<47:40>(v2053)
  t147 = extract<39:32>(v2053)
  t148 = extract<31:24>(v2053)
  t149 = extract<23:16>(v2053)
  t150 = extract<15:8>(v2053)
  t151 = extract<63:56>(v2057)
  t152 = extract<55:48>(v2057)
  t153 = extract<47:40>(v2057)
  t154 = extract<39:32>(v2057)
  t155 = extract<31:24>(v2057)
  t156 = extract<23:16>(v2057)
  t157 = extract<15:8>(v2057)
  t158 = extract<63:56>(v2794)
  t159 = extract<55:48>(v2794)
  t160 = extract<47:40>(v2794)
  t161 = extract<39:32>(v2794)
  t162 = extract<31:24>(v2794)
  t163 = extract<23:16>(v2794)
  t164 = extract<15:8>(v2794)
  t165 = extract<63:56>(v2851)
  t166 = extract<55:48>(v2851)
  t167 = extract<47:40>(v2851)
  t168 = extract<39:32>(v2851)
  t169 = extract<31:24>(v2851)
  t170 = extract<23:16>(v2851)
  t171 = extract<15:8>(v2851)
  t172 = extract<63:56>(v4288)
  t173 = extract<55:48>(v4288)
  t174 = extract<47:40>(v4288)
  t175 = extract<39:32>(v4288)
  t176 = extract<31:24>(v4288)
  t177 = extract<23:16>(v4288)
  t178 = extract<15:8>(v4288)
  t179 = extract<63:56>(v4309)
  t180 = extract<55:48>(v4309)
  t181 = extract<47:40>(v4309)
  t182 = extract<39:32>(v4309)
  t183 = extract<31:24>(v4309)
  t184 = extract<23:16>(v4309)
  t185 = extract<15:8>(v4309)
  t186 = extract<63:56>(v4390)
  t187 = extract<55:48>(v4390)
  t188 = extract<47:40>(v4390)
  t189 = extract<39:32>(v4390)
  t190 = extract<31:24>(v4390)
  t191 = extract<23:16>(v4390)
  t192 = extract<15:8>(v4390)
  t193 = extract<63:56>(v4409)
  t194 = extract<55:48>(v4409)
  t195 = extract<47:40>(v4409)
  t196 = extract<39:32>(v4409)
  t197 = extract<31:24>(v4409)
  t198 = extract<23:16>(v4409)
  t199 = extract<15:8>(v4409)
  t200 = extract<63:56>(v4422)
  t201 = extract<55:48>(v4422)
  t202 = extract<47:40>(v4422)
  t203 = extract<39:32>(v4422)
  t204 = extract<31:24>(v4422)
  t205 = extract<23:16>(v4422)
  t206 = extract<15:8>(v4422)
  t207 = extract<63:56>(v4437)
  t208 = extract<55:48>(v4437)
  t209 = extract<47:40>(v4437)
  t210 = extract<39:32>(v4437)
  t211 = extract<31:24>(v4437)
  t212 = extract<23:16>(v4437)
  t213 = extract<15:8>(v4437)
  t214 = extract<63:56>(v4450)
  t215 = extract<55:48>(v4450)
  t216 = extract<47:40>(v4450)
  t217 = extract<39:32>(v4450)
  t218 = extract<31:24>(v4450)
  t219 = extract<23:16>(v4450)
  t220 = extract<15:8>(v4450)
  t221 = extract<63:56>(v4463)
  t222 = extract<55:48>(v4463)
  t223 = extract<47:40>(v4463)
  t224 = extract<39:32>(v4463)
  t225 = extract<31:24>(v4463)
  t226 = extract<23:16>(v4463)
  t227 = extract<15:8>(v4463)
  t228 = extract<63:56>(v4489)
  t229 = extract<55:48>(v4489)
  t230 = extract<47:40>(v4489)
  t231 = extract<39:32>(v4489)
  t232 = extract<31:24>(v4489)
  t233 = extract<23:16>(v4489)
  t234 = extract<15:8>(v4489)
  t235 = extract<63:56>(v5265)
  t236 = extract<55:48>(v5265)
  t237 = extract<47:40>(v5265)
  t238 = extract<39:32>(v5265)
  t239 = extract<31:24>(v5265)
  t240 = extract<23:16>(v5265)
  t241 = extract<15:8>(v5265)
  t242 = extract<63:56>(v5292)
  t243 = extract<55:48>(v5292)
  t244 = extract<47:40>(v5292)
  t245 = extract<39:32>(v5292)
  t246 = extract<31:24>(v5292)
  t247 = extract<23:16>(v5292)
  t248 = extract<15:8>(v5292)
  t249 = extract<63:56>(v5315)
  t250 = extract<55:48>(v5315)
  t251 = extract<47:40>(v5315)
  t252 = extract<39:32>(v5315)
  t253 = extract<31:24>(v5315)
  t254 = extract<23:16>(v5315)
  t255 = extract<15:8>(v5315)
  t256 = extract<63:56>(v5330)
  t257 = extract<55:48>(v5330)
  t258 = extract<47:40>(v5330)
  t259 = extract<39:32>(v5330)
  t260 = extract<31:24>(v5330)
  t261 = extract<23:16>(v5330)
  t262 = extract<15:8>(v5330)
  t263 = extract<63:56>(v5349)
  t264 = extract<55:48>(v5349)
  t265 = extract<47:40>(v5349)
  t266 = extract<39:32>(v5349)
  t267 = extract<31:24>(v5349)
  t268 = extract<23:16>(v5349)
  t269 = extract<15:8>(v5349)
  t270 = extract<63:56>(v5378)
  t271 = extract<55:48>(v5378)
  t272 = extract<47:40>(v5378)
  t273 = extract<39:32>(v5378)
  t274 = extract<31:24>(v5378)
  t275 = extract<23:16>(v5378)
  t276 = extract<15:8>(v5378)
  t277 = extract<63:56>(v6219)
  t278 = extract<55:48>(v6219)
  t279 = extract<47:40>(v6219)
  t280 = extract<39:32>(v6219)
  t281 = extract<31:24>(v6219)
  t282 = extract<23:16>(v6219)
  t283 = extract<15:8>(v6219)
  t284 = extract<63:56>(v6454)
  t285 = extract<55:48>(v6454)
  t286 = extract<47:40>(v6454)
  t287 = extract<39:32>(v6454)
  t288 = extract<31:24>(v6454)
  t289 = extract<23:16>(v6454)
  t290 = extract<15:8>(v6454)
  t291 = extract<63:56>(v6765)
  t292 = extract<55:48>(v6765)
  t293 = extract<47:40>(v6765)
  t294 = extract<39:32>(v6765)
  t295 = extract<31:24>(v6765)
  t296 = extract<23:16>(v6765)
  t297 = extract<15:8>(v6765)
  t298 = extract<63:56>(v6881)
  t299 = extract<55:48>(v6881)
  t300 = extract<47:40>(v6881)
  t301 = extract<39:32>(v6881)
  t302 = extract<31:24>(v6881)
  t303 = extract<23:16>(v6881)
  t304 = extract<15:8>(v6881)
  t305 = extract<63:56>(v6926)
  t306 = extract<55:48>(v6926)
  t307 = extract<47:40>(v6926)
  t308 = extract<39:32>(v6926)
  t309 = extract<31:24>(v6926)
  t310 = extract<23:16>(v6926)
  t311 = extract<15:8>(v6926)
  t312 = extract<63:56>(v7019)
  t313 = extract<55:48>(v7019)
  t314 = extract<47:40>(v7019)
  t315 = extract<39:32>(v7019)
  t316 = extract<31:24>(v7019)
  t317 = extract<23:16>(v7019)
  t318 = extract<15:8>(v7019)
  t319 = extract<63:56>(v7207)
  t320 = extract<55:48>(v7207)
  t321 = extract<47:40>(v7207)
  t322 = extract<39:32>(v7207)
  t323 = extract<31:24>(v7207)
  t324 = extract<23:16>(v7207)
  t325 = extract<15:8>(v7207)
  t326 = extract<63:56>(v7165)
  t327 = extract<55:48>(v7165)
  t328 = extract<47:40>(v7165)
  t329 = extract<39:32>(v7165)
  t330 = extract<31:24>(v7165)
  t331 = extract<23:16>(v7165)
  t332 = extract<15:8>(v7165)
  t333 = extract<63:56>(v7199)
  t334 = extract<55:48>(v7199)
  t335 = extract<47:40>(v7199)
  t336 = extract<39:32>(v7199)
  t337 = extract<31:24>(v7199)
  t338 = extract<23:16>(v7199)
  t339 = extract<15:8>(v7199)
  t340 = (v7193 & v7342)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b2dfc2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180bce17c: mov rbp, rsp
    rbp = v2770;

    // 0x180bce186: mov r11, r12
    r11 = v2673;

    // 0x180bce189: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x180bce198: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x180bce1a0: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180bce1ac: sub rdx, rcx
    rdx = t1;

    // 0x180bce1c5: imul rdx, rax
    rdx = v2813;

    // 0x180bce1df: mov r12, rax
    r12 = v2883;

    // 0x180bce1f4: mov r15, rax
    r15 = v2904;

    // 0x180bce201: mov rsi, r13
    rsi = v2807;

    // 0x180bce204: xor rsi, rdx
    rsi = v2908;

    // 0x180bce20b: mov rcx, rsi
    rcx = v2919;

    // 0x180bce212: mov rdi, rsi
    rdi = v2919;

    // 0x180bce229: mov r9, r13
    r9 = v2807;

    // 0x180bce22c: xor r9, r8
    r9 = v2955;

    // 0x180bce233: mov rcx, r9
    rcx = v2966;

    // 0x180bce23a: mov rsi, r9
    rsi = v2966;

    // 0x180bce25c: mov r9, r13
    r9 = v2807;

    // 0x180bce25f: xor r9, r8
    r9 = v3017;

    // 0x180bce266: mov rcx, r9
    rcx = v3028;

    // 0x180bce26d: mov r10, r9
    r10 = v3028;

    // 0x180bce2a5: mov r9, r13
    r9 = v2807;

    // 0x180bce2a8: xor r9, rdi
    r9 = v3094;

    // 0x180bce2af: mov rcx, r9
    rcx = v3105;

    // 0x180bce2b6: mov r10, r9
    r10 = v3105;

    // 0x180bce2ea: mov r9, r13
    r9 = v2807;

    // 0x180bce2ed: xor r9, r8
    r9 = v3177;

    // 0x180bce2f4: mov rcx, r9
    rcx = v3188;

    // 0x180bce2fb: mov r10, r9
    r10 = v3188;

    // 0x180bce326: mov rax, rcx
    rax = v3249;

    // 0x180bce337: mov rsi, r13
    rsi = v2807;

    // 0x180bce33a: xor rsi, r8
    rsi = v3269;

    // 0x180bce341: mov rcx, rsi
    rcx = v3280;

    // 0x180bce348: mov rdi, rsi
    rdi = v3280;

    // 0x180bce35f: mov r10, r13
    r10 = v2807;

    // 0x180bce362: xor r10, r9
    r10 = v3316;

    // 0x180bce369: mov rcx, r10
    rcx = v3327;

    // 0x180bce370: mov rsi, r10
    rsi = v3327;

    // 0x180bce392: mov r9, r13
    r9 = v2807;

    // 0x180bce395: xor r9, r8
    r9 = v3378;

    // 0x180bce39c: mov rcx, r9
    rcx = v3389;

    // 0x180bce3a3: mov r10, r9
    r10 = v3389;

    // 0x180bce3e9: sub rdi, rdx
    rdi = v3478;

    // 0x180bce3f3: imul rdi, rax
    rdi = v3480;

    // 0x180bce407: mov r9, r13
    r9 = v2807;

    // 0x180bce40a: xor r9, r8
    r9 = v3514;

    // 0x180bce411: mov rcx, r9
    rcx = v3525;

    // 0x180bce418: mov r10, r9
    r10 = v3525;

    // 0x180bce44c: mov rax, r8
    rax = v3595;

    // 0x180bce45d: mov r9, r13
    r9 = v2807;

    // 0x180bce460: xor r9, r8
    r9 = v3615;

    // 0x180bce467: mov rcx, r9
    rcx = v3626;

    // 0x180bce46e: mov r10, r9
    r10 = v3626;

    // 0x180bce482: add rdi, rdx
    rdi = v3501;

    // 0x180bce499: add r12, rdi
    r12 = v3673;

    // 0x180bce4a6: mov r8, r13
    r8 = v2807;

    // 0x180bce4a9: xor r8, rdi
    r8 = v3711;

    // 0x180bce4b0: mov rcx, r8
    rcx = v3722;

    // 0x180bce4b7: mov rsi, r8
    rsi = v3722;

    // 0x180bce4cb: mov r10, r13
    r10 = v2807;

    // 0x180bce4ce: xor r10, r9
    r10 = v3751;

    // 0x180bce4d5: mov rcx, r10
    rcx = v3762;

    // 0x180bce4dc: mov rdx, r10
    rdx = v3762;

    // 0x180bce50e: mov r8, r13
    r8 = v2807;

    // 0x180bce511: xor r8, rsi
    r8 = v3829;

    // 0x180bce518: mov rcx, r8
    rcx = v3840;

    // 0x180bce51f: mov r9, r8
    r9 = v3840;

    // 0x180bce561: imul rsi, rax
    rsi = v3918;

    // 0x180bce565: mov r9, rsi
    r9 = v3939;

    // 0x180bce578: mov rdi, r13
    rdi = v2807;

    // 0x180bce57b: xor rdi, rsi
    rdi = v3954;

    // 0x180bce582: mov rcx, rdi
    rcx = v3965;

    // 0x180bce589: mov r8, rdi
    r8 = v3965;

    // 0x180bce5bb: mov rax, rsi
    rax = v4035;

    // 0x180bce5cf: mov rdi, r13
    rdi = v2807;

    // 0x180bce5d2: xor rdi, rsi
    rdi = v4055;

    // 0x180bce5d9: mov rcx, rdi
    rcx = v4066;

    // 0x180bce5e0: mov r8, rdi
    r8 = v4066;

    // 0x180bce613: add rcx, r9
    rcx = v3943;

    // 0x180bce624: mov rax, qword ptr [r11]
    rax = v2710;

    // 0x180bce642: mov rcx, qword ptr [r11 + 0xc0]
    rcx = v2398;

    // 0x180bce650: mov rax, rcx
    rax = v4257;

    // 0x180bce65d: mov rsi, qword ptr [r11 + 0x78]
    rsi = v2048;

    // 0x180bce661: add rsi, rax
    rsi = t2;

    // 0x180bce66b: mov rsi, qword ptr [r11 + 0x138]
    rsi = v2053;

    // 0x180bce672: add rsi, rax
    rsi = t3;

    // 0x180bce6ae: mov rcx, qword ptr [r11 + 0x80]
    rcx = v2049;

    // 0x180bce6b5: add rcx, rax
    rcx = t4;

    // 0x180bce6bf: mov rax, qword ptr [r11 + 8]
    rax = v2059;

    // 0x180bce6c7: mov rax, qword ptr [r11 + 0x38]
    rax = v2050;

    // 0x180bce6d2: mov rax, qword ptr [r11 + 0x50]
    rax = v2234;

    // 0x180bce6d6: mov rcx, qword ptr [r11 + 0xa0]
    rcx = v2055;

    // 0x180bce6e4: mov rdx, qword ptr [r11 + 0xb8]
    rdx = v2054;

    // 0x180bce6f2: mov rdx, qword ptr [r11 + 0xc8]
    rdx = v2051;

    // 0x180bce708: mov rdx, qword ptr [r11 + 0x120]
    rdx = v2058;

    // 0x180bce716: mov rsi, qword ptr [r11 + 0x178]
    rsi = v2057;

    // 0x180bce721: mov rdi, qword ptr [rbp - 8]
    rdi = v2851;

    // 0x180bce734: mov r8, r15
    r8 = v4508;

    // 0x180bce748: mov r10, r8
    r10 = v4545;

    // 0x180bce74f: or r9, r10
    r9 = v4512;

    // 0x180bce752: mov r10, r15
    r10 = v4508;

    // 0x180bce781: or r10, r11
    r10 = v4611;

    // 0x180bce784: mov r9, r15
    r9 = v4508;

    // 0x180bce7a3: btr r10, 0x3f
    r10 = v4632;

    // 0x180bce7ab: add r10, rdi
    r10 = v4683;

    // 0x180bce7cb: mov r9, qword ptr [rbp - 0x48]
    r9 = v2838;

    // 0x180bce7cf: imul r10, r9
    r10 = v4691;

    // 0x180bce7f8: mov rdi, rcx
    rdi = v4437;

    // 0x180bce7fb: sub rdi, rdx
    rdi = t5;

    // 0x180bce7fe: imul rdi, r9
    rdi = v4775;

    // 0x180bce813: mov r8, rax
    r8 = v4435;

    // 0x180bce829: imul rdi, r9
    rdi = v4827;

    // 0x180bce82d: mov rbx, r9
    rbx = v4726;

    // 0x180bce890: imul r8, qword ptr [rbp - 0x10]
    r8 = v4922;

    // 0x180bce8b5: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2906;

    // 0x180bce8b9: imul r10, rcx
    r10 = v4961;

    // 0x180bce8ea: imul r11, rbx
    r11 = v5002;

    // 0x180bce905: sub r9, r13
    r9 = v5051;

    // 0x180bce915: imul r10, rbx
    r10 = v5079;

    // 0x180bce919: add r10, r13
    r10 = v5087;

    // 0x180bce93a: mov r9, rdx
    r9 = v4504;

    // 0x180bce94d: mov rax, rcx
    rax = v4969;

    // 0x180bce956: imul r10, rdi
    r10 = v5141;

    // 0x180bce972: sub rsi, rdx
    rsi = t6;

    // 0x180bce975: mov r10, rdx
    r10 = v4504;

    // 0x180bce978: mov rdi, rbx
    rdi = v4839;

    // 0x180bce97b: imul rdi, rsi
    rdi = v5187;

    // 0x180bce993: add r8, rsi
    r8 = t7;

    // 0x180bce9a0: add r9, r8
    r9 = t8;

    // 0x180bce9a3: mov r8, qword ptr [rbp - 0x20]
    r8 = v3595;

    // 0x180bce9a7: or r8, qword ptr [rbp - 0x18]
    r8 = v3488;

    // 0x180bce9af: mov rax, qword ptr [rbp - 0x68]
    rax = v4463;

    // 0x180bce9b3: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4409;

    // 0x180bce9b7: sub rax, rdx
    rax = t9;

    // 0x180bce9be: mov r11, qword ptr [rbp - 0x60]
    r11 = v3249;

    // 0x180bce9c2: mov rsi, r11
    rsi = v5284;

    // 0x180bce9c9: lea rax, [rsi + rdx]
    rax = v5263;

    // 0x180bce9d1: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4476;

    // 0x180bce9d5: sub rcx, rax
    rcx = t10;

    // 0x180bce9d8: imul rcx, r8
    rcx = v5307;

    // 0x180bce9e3: add rsi, rcx
    rsi = v5315;

    // 0x180bce9ed: neg rsi
    rsi = t11;

    // 0x180bce9f4: mov rax, rsi
    rax = v5349;

    // 0x180bce9f7: sub rax, rdx
    rax = t12;

    // 0x180bce9fa: add rax, qword ptr [rdi + r10]
    rax = t13;

    // 0x180bcea0c: mov r13, r15
    r13 = v4508;

    // 0x180bcea0f: xor r13, r8
    r13 = v5397;

    // 0x180bcea16: mov rcx, r13
    rcx = v5408;

    // 0x180bcea1d: mov r10, r13
    r10 = v5408;

    // 0x180bcea46: mov r13, r15
    r13 = v4508;

    // 0x180bcea49: xor r13, rdx
    r13 = v5458;

    // 0x180bcea50: mov rcx, r13
    rcx = v5469;

    // 0x180bcea57: mov r8, r13
    r8 = v5469;

    // 0x180bcea82: mov rax, r15
    rax = v4508;

    // 0x180bcea85: xor rax, r10
    rax = v5525;

    // 0x180bcea8c: mov rcx, rax
    rcx = v5536;

    // 0x180bcea93: mov r13, rax
    r13 = v5536;

    // 0x180bceab4: imul r9, rbx
    r9 = v5233;

    // 0x180bceaba: mov rsi, rbx
    rsi = v4839;

    // 0x180bceac3: imul rdi, rbx
    rdi = v5439;

    // 0x180bcead7: mov r10, r15
    r10 = v4508;

    // 0x180bceada: xor r10, rdx
    r10 = v5622;

    // 0x180bceae1: mov rcx, r10
    rcx = v5633;

    // 0x180bceae8: mov r13, r10
    r13 = v5633;

    // 0x180bceb2b: xor r15, rax
    r15 = v5719;

    // 0x180bceb32: mov rcx, r15
    rcx = v5728;

    // 0x180bceb39: mov r9, r15
    r9 = v5728;

    // 0x180bceb54: sub r9, qword ptr [rbp - 0x38]
    r9 = v5783;

    // 0x180bceb7d: add rcx, rax
    rcx = v5827;

    // 0x180bceb80: mov r15, rcx
    r15 = v5839;

    // 0x180bceb87: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4422;

    // 0x180bceb8e: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4489;

    // 0x180bceb95: sub rdi, rsi
    rdi = t14;

    // 0x180bceb98: mov rax, r11
    rax = v5284;

    // 0x180bceb9b: mov rcx, r11
    rcx = v5284;

    // 0x180bceba2: add rsi, rax
    rsi = v5862;

    // 0x180bceba5: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4450;

    // 0x180bcebac: sub r9, rsi
    r9 = t15;

    // 0x180bcebaf: mov r11, rsi
    r11 = v5880;

    // 0x180bcebb2: mov r13, qword ptr [rbp - 8]
    r13 = v5243;

    // 0x180bcebb6: imul r9, r13
    r9 = v5890;

    // 0x180bcebba: add rax, r9
    rax = v5902;

    // 0x180bcebbd: sub rdi, rax
    rdi = t16;

    // 0x180bcebd8: add rsi, rax
    rsi = v5928;

    // 0x180bcebdb: imul rsi, qword ptr [rbp - 0x18]
    rsi = v5930;

    // 0x180bcebfd: sub rax, rsi
    rax = v5953;

    // 0x180bcec0d: mov r14, qword ptr [rbp - 0x130]
    r14 = v3926;

    // 0x180bcec14: imul rsi, r14
    rsi = v5996;

    // 0x180bcec2c: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4035;

    // 0x180bcec3b: sub rax, r8
    rax = v6021;

    // 0x180bcec4b: imul r8, rbx
    r8 = v6066;

    // 0x180bcec6b: or r10, rbx
    r10 = v5607;

    // 0x180bcec6e: mov r8, qword ptr [rbp - 0x70]
    r8 = v4476;

    // 0x180bcec72: sub r8, r11
    r8 = t17;

    // 0x180bcec75: sub rdx, r11
    rdx = t18;

    // 0x180bcec78: lea rax, [r11 + r9]
    rax = t19;

    // 0x180bcec7c: sub r8, r9
    r8 = t20;

    // 0x180bcec7f: sub rdx, r9
    rdx = t21;

    // 0x180bcec82: imul r8, r14
    r8 = v6149;

    // 0x180bcec86: add rax, r8
    rax = t22;

    // 0x180bcec89: sub rdi, r8
    rdi = t23;

    // 0x180bcec8c: sub rdx, r8
    rdx = t24;

    // 0x180bcec93: mov r8, rsi
    r8 = v6039;

    // 0x180bcec96: add rax, rdi
    rax = v6169;

    // 0x180bcec99: sub rdx, rdi
    rdx = v6185;

    // 0x180bcec9c: imul rdx, r10
    rdx = v6207;

    // 0x180bceca0: add rdx, rax
    rdx = t25;

    // 0x180bceca3: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v2792;

    // 0x180bcecbb: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2809;

    // 0x180bcecc5: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4226;

    // 0x180bcecf7: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4288;

    // 0x180bcecfe: add rsi, rdx
    rsi = t26;

    // 0x180bced01: mov rax, rcx
    rax = v5874;

    // 0x180bced04: mov r9, rcx
    r9 = v5874;

    // 0x180bced0b: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4309;

    // 0x180bced12: sub rcx, r9
    rcx = v6320;

    // 0x180bced15: add rcx, rdx
    rcx = t27;

    // 0x180bced18: mov r12, rcx
    r12 = v6330;

    // 0x180bced1b: imul r12, r13
    r12 = v6338;

    // 0x180bced1f: mov rdx, r11
    rdx = v6274;

    // 0x180bced22: sub rdx, r9
    rdx = v6344;

    // 0x180bced25: sub rdx, r12
    rdx = t28;

    // 0x180bced28: sub rsi, r9
    rsi = v6304;

    // 0x180bced2b: sub rsi, r12
    rsi = t29;

    // 0x180bced2e: sub rcx, r12
    rcx = t30;

    // 0x180bced31: add r9, r15
    r9 = v6292;

    // 0x180bced34: add r9, r12
    r9 = t31;

    // 0x180bced37: imul rdx, r14
    rdx = v6354;

    // 0x180bced3b: sub rsi, rdx
    rsi = t32;

    // 0x180bced3e: sub rcx, rdx
    rcx = t33;

    // 0x180bced41: add r9, rdx
    r9 = t34;

    // 0x180bced48: sub rcx, rsi
    rcx = v6414;

    // 0x180bced4b: add r9, rsi
    r9 = v6422;

    // 0x180bced4e: imul rcx, r10
    rcx = v6434;

    // 0x180bced52: add r9, rcx
    r9 = t35;

    // 0x180bced66: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4843;

    // 0x180bced74: mov rdx, rax
    rdx = v6312;

    // 0x180bced77: mov rax, qword ptr [rbp - 0x110]
    rax = v4390;

    // 0x180bced82: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4369;

    // 0x180bced89: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5174;

    // 0x180bced90: add rsi, rdi
    rsi = v6500;

    // 0x180bced93: sub rsi, rdx
    rsi = v6504;

    // 0x180bced96: imul rsi, r13
    rsi = v6512;

    // 0x180bced9a: sub rcx, rdx
    rcx = v6484;

    // 0x180bced9d: add rdx, rsi
    rdx = v6520;

    // 0x180bceda3: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4330;

    // 0x180bcedad: mov r9, r12
    r9 = v6550;

    // 0x180bcedc0: imul r9, r14
    r9 = v6570;

    // 0x180bcedc4: mov r13, r14
    r13 = v6004;

    // 0x180bcedc7: sub rax, rdx
    rax = t36;

    // 0x180bcedca: sub rax, r9
    rax = t37;

    // 0x180bcedd1: mov r14, r8
    r14 = v6197;

    // 0x180bcedd7: sub rcx, rax
    rcx = v6606;

    // 0x180bcedda: mov r8, rax
    r8 = v6600;

    // 0x180bcedfe: add rdx, r9
    rdx = v6578;

    // 0x180bcee01: add rdx, r8
    rdx = v6660;

    // 0x180bcee04: imul rax, r10
    rax = v6626;

    // 0x180bcee12: add rdi, qword ptr [rbp - 0xd8]
    rdi = t38;

    // 0x180bcee19: mov rax, qword ptr [rbp - 8]
    rax = v5243;

    // 0x180bcee1d: or rax, qword ptr [rbp - 0x60]
    rax = v6707;

    // 0x180bcee25: imul rax, rdi
    rax = v6699;

    // 0x180bcee29: mov rsi, rdi
    rsi = v6699;

    // 0x180bcee2c: sub r12, rax
    r12 = t39;

    // 0x180bcee39: add r12, rdx
    r12 = t40;

    // 0x180bcee3c: mov r9, qword ptr [rbp - 0x68]
    r9 = v5265;

    // 0x180bcee40: sub r9, qword ptr [rbp - 0xb0]
    r9 = t41;

    // 0x180bcee47: mov rdx, r13
    rdx = v6582;

    // 0x180bcee4a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5349;

    // 0x180bcee4e: imul rdi, r13
    rdi = v6763;

    // 0x180bcee56: sub r9, rdi
    r9 = t42;

    // 0x180bcee5d: mov r8, qword ptr [rbp - 0x50]
    r8 = v5378;

    // 0x180bcee61: sub r8, rdi
    r8 = t43;

    // 0x180bcee64: sub r8, r9
    r8 = v6794;

    // 0x180bcee67: mov r13, r9
    r13 = v6788;

    // 0x180bcee6a: imul r8, r10
    r8 = v6802;

    // 0x180bcee6e: mov rdi, r8
    rdi = v6812;

    // 0x180bcee71: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4754;

    // 0x180bcee78: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2807;

    // 0x180bcee7f: sub r8, r9
    r8 = v6818;

    // 0x180bcee82: imul r8, r10
    r8 = v6822;

    // 0x180bcee86: or r10, r14
    r10 = v6122;

    // 0x180bcee8c: add rax, rcx
    rax = t44;

    // 0x180bcee8f: imul r12, rdx
    r12 = v6743;

    // 0x180bcee93: sub rsi, r12
    rsi = t45;

    // 0x180bcee96: add rax, r12
    rax = t46;

    // 0x180bcee99: imul rsi, r10
    rsi = v6861;

    // 0x180bcee9d: add rax, rsi
    rax = t47;

    // 0x180bceea7: mov rax, qword ptr [rbp - 0xb8]
    rax = v5315;

    // 0x180bceeae: add rax, qword ptr [rbp - 0x58]
    rax = t48;

    // 0x180bceeb2: add rax, qword ptr [rbp - 0x10]
    rax = t49;

    // 0x180bceeb6: add rax, r13
    rax = v6910;

    // 0x180bceeb9: add rdi, rax
    rdi = t50;

    // 0x180bceec3: mov rax, qword ptr [rbp - 0x140]
    rax = v2794;

    // 0x180bceed4: add rax, rcx
    rax = t51;

    // 0x180bceed7: add rax, qword ptr [rbp - 0x138]
    rax = t52;

    // 0x180bceede: mov rcx, qword ptr [rbp - 8]
    rcx = v6709;

    // 0x180bceee2: imul rcx, rax
    rcx = v6957;

    // 0x180bceee6: sub r11, rcx
    r11 = t53;

    // 0x180bceee9: imul r11, rdx
    r11 = v6971;

    // 0x180bceeed: sub rax, rcx
    rax = t54;

    // 0x180bceef0: sub rax, r11
    rax = t55;

    // 0x180bceef3: imul rax, r10
    rax = v6991;

    // 0x180bceef7: add rcx, r15
    rcx = t56;

    // 0x180bceefa: add rcx, r11
    rcx = t57;

    // 0x180bceefd: add rcx, rax
    rcx = t58;

    // 0x180bcef07: add r8, r9
    r8 = v6830;

    // 0x180bcef20: add rax, qword ptr [rbp - 0xc8]
    rax = v4435;

    // 0x180bcef2b: add rax, qword ptr [rbp - 0x20]
    rax = v7071;

    // 0x180bcef33: add rax, qword ptr [rbp - 0x40]
    rax = v7087;

    // 0x180bcef3b: add rax, qword ptr [rbp - 0x30]
    rax = v7103;

    // 0x180bcef50: mov r12, rbx
    r12 = v6227;

    // 0x180bcef5a: pop rbp
    rbp = v2057;

    // 0x18039259b: mov rsp, r12
    rsp = v7137;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6219;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6454;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6680;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6881;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6926;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7019;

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
    rax = v7038;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7181;

    // 0x18014a178: mov rax, rcx
    rax = v7179;

    // 0x18014a185: mov rsi, rcx
    rsi = v7179;

    // 0x18014a188: imul rsi, r11
    rsi = t59;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7287;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t60;

    // 0x18014a193: mov rcx, rsi
    rcx = v7287;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t61;

    // 0x18014a19a: shr rdx, cl
    rdx = t62;

    // 0x18014a19d: xor rdx, rsi
    rdx = t63;

    // 0x18014a1a0: imul rdx, r11
    rdx = t64;

    // 0x18014a1a4: xor rdx, rax
    rdx = t65;

    // 0x18014a1b1: imul rax, rdx
    rax = t66;

    // 0x18014a1bf: xor rcx, rax
    rcx = t67;

    // 0x18014a1d1: imul rdx, rax
    rdx = t68;

    // 0x18014a1df: xor rsi, rdx
    rsi = t69;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7342;

    // 0x18014a1ea: mov rax, r11
    rax = v7372;

    // 0x18014a1ed: mul r10
    rax = t70;
    rdx = t71;

    // 0x18014a1f0: div r8
    rax = t72;
    rdx = t73;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t74;
    *(uint8_t*)0x7fff001fee4e = t75;
    *(uint8_t*)0x7fff001fee4d = t76;
    *(uint8_t*)0x7fff001fee4c = t77;
    *(uint8_t*)0x7fff001fee4b = t78;
    *(uint8_t*)0x7fff001fee4a = t79;
    *(uint8_t*)0x7fff001fee49 = t80;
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
    *(uint8_t*)0x7fff001fee7f = t81;
    *(uint8_t*)0x7fff001fee7e = t82;
    *(uint8_t*)0x7fff001fee7d = t83;
    *(uint8_t*)0x7fff001fee7c = t84;
    *(uint8_t*)0x7fff001fee7b = t85;
    *(uint8_t*)0x7fff001fee7a = t86;
    *(uint8_t*)0x7fff001fee79 = t87;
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
    *(uint8_t*)0x7fff001fee27 = t88;
    *(uint8_t*)0x7fff001fee26 = t89;
    *(uint8_t*)0x7fff001fee25 = t90;
    *(uint8_t*)0x7fff001fee24 = t91;
    *(uint8_t*)0x7fff001fee23 = t92;
    *(uint8_t*)0x7fff001fee22 = t93;
    *(uint8_t*)0x7fff001fee21 = t94;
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
    *(uint8_t*)0x7fff001feebf = t95;
    *(uint8_t*)0x7fff001feebe = t96;
    *(uint8_t*)0x7fff001feebd = t97;
    *(uint8_t*)0x7fff001feebc = t98;
    *(uint8_t*)0x7fff001feebb = t99;
    *(uint8_t*)0x7fff001feeba = t100;
    *(uint8_t*)0x7fff001feeb9 = t101;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t102;
    *(uint8_t*)0x7fff001feec6 = t103;
    *(uint8_t*)0x7fff001feec5 = t104;
    *(uint8_t*)0x7fff001feec4 = t105;
    *(uint8_t*)0x7fff001feec3 = t106;
    *(uint8_t*)0x7fff001feec2 = t107;
    *(uint8_t*)0x7fff001feec1 = t108;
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
    *(uint8_t*)0x7fff001feee7 = t109;
    *(uint8_t*)0x7fff001feee6 = t110;
    *(uint8_t*)0x7fff001feee5 = t111;
    *(uint8_t*)0x7fff001feee4 = t112;
    *(uint8_t*)0x7fff001feee3 = t113;
    *(uint8_t*)0x7fff001feee2 = t114;
    *(uint8_t*)0x7fff001feee1 = t115;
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
    *(uint8_t*)0x7fff001feeff = t116;
    *(uint8_t*)0x7fff001feefe = t117;
    *(uint8_t*)0x7fff001feefd = t118;
    *(uint8_t*)0x7fff001feefc = t119;
    *(uint8_t*)0x7fff001feefb = t120;
    *(uint8_t*)0x7fff001feefa = t121;
    *(uint8_t*)0x7fff001feef9 = t122;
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
    *(uint8_t*)0x7fff001fef0f = t123;
    *(uint8_t*)0x7fff001fef0e = t124;
    *(uint8_t*)0x7fff001fef0d = t125;
    *(uint8_t*)0x7fff001fef0c = t126;
    *(uint8_t*)0x7fff001fef0b = t127;
    *(uint8_t*)0x7fff001fef0a = t128;
    *(uint8_t*)0x7fff001fef09 = t129;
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
    *(uint8_t*)0x7fff001fef37 = t130;
    *(uint8_t*)0x7fff001fef36 = t131;
    *(uint8_t*)0x7fff001fef35 = t132;
    *(uint8_t*)0x7fff001fef34 = t133;
    *(uint8_t*)0x7fff001fef33 = t134;
    *(uint8_t*)0x7fff001fef32 = t135;
    *(uint8_t*)0x7fff001fef31 = t136;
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
    *(uint8_t*)0x7fff001fef67 = t137;
    *(uint8_t*)0x7fff001fef66 = t138;
    *(uint8_t*)0x7fff001fef65 = t139;
    *(uint8_t*)0x7fff001fef64 = t140;
    *(uint8_t*)0x7fff001fef63 = t141;
    *(uint8_t*)0x7fff001fef62 = t142;
    *(uint8_t*)0x7fff001fef61 = t143;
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
    *(uint8_t*)0x7fff001fef7f = t144;
    *(uint8_t*)0x7fff001fef7e = t145;
    *(uint8_t*)0x7fff001fef7d = t146;
    *(uint8_t*)0x7fff001fef7c = t147;
    *(uint8_t*)0x7fff001fef7b = t148;
    *(uint8_t*)0x7fff001fef7a = t149;
    *(uint8_t*)0x7fff001fef79 = t150;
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
    *(uint8_t*)0x7fff001fefbf = t151;
    *(uint8_t*)0x7fff001fefbe = t152;
    *(uint8_t*)0x7fff001fefbd = t153;
    *(uint8_t*)0x7fff001fefbc = t154;
    *(uint8_t*)0x7fff001fefbb = t155;
    *(uint8_t*)0x7fff001fefba = t156;
    *(uint8_t*)0x7fff001fefb9 = t157;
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

    // 0x1803d47be: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b2dfd3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b2dfe4: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xec;
    *(uint8_t*)0x7fff001fefde = 0xf9;
    *(uint8_t*)0x7fff001fefdd = 0xd6;
    *(uint8_t*)0x7fff001fefdc = 0xe7;
    *(uint8_t*)0x7fff001fefdb = 0x28;
    *(uint8_t*)0x7fff001fefda = 0x9f;
    *(uint8_t*)0x7fff001fefd9 = 0xf7;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180bce17b: push rbp
    *(uint8_t*)0x7fff001fee37 = t151;
    *(uint8_t*)0x7fff001fee36 = t152;
    *(uint8_t*)0x7fff001fee35 = t153;
    *(uint8_t*)0x7fff001fee34 = t154;
    *(uint8_t*)0x7fff001fee33 = t155;
    *(uint8_t*)0x7fff001fee32 = t156;
    *(uint8_t*)0x7fff001fee31 = t157;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180bce191: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t158;
    *(uint8_t*)0x7fff001fecf6 = t159;
    *(uint8_t*)0x7fff001fecf5 = t160;
    *(uint8_t*)0x7fff001fecf4 = t161;
    *(uint8_t*)0x7fff001fecf3 = t162;
    *(uint8_t*)0x7fff001fecf2 = t163;
    *(uint8_t*)0x7fff001fecf1 = t164;
    *(uint64_t*)0x7fff001fecf0 = v2794;

    // 0x180bce1bb: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x25035457f828087e;

    // 0x180bce1c1: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2838;

    // 0x180bce1c9: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t165;
    *(uint8_t*)0x7fff001fee2e = t166;
    *(uint8_t*)0x7fff001fee2d = t167;
    *(uint8_t*)0x7fff001fee2c = t168;
    *(uint8_t*)0x7fff001fee2b = t169;
    *(uint8_t*)0x7fff001fee2a = t170;
    *(uint8_t*)0x7fff001fee29 = t171;
    *(uint64_t*)0x7fff001fee28 = v2851;

    // 0x180bce1d9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x838780cf809aaf0e;

    // 0x180bce1ee: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6289c02a284825a6;

    // 0x180bce319: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf6c6d9e281039669;

    // 0x180bce329: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3249;

    // 0x180bce3d5: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v2885;

    // 0x180bce3ef: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3488;

    // 0x180bce439: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x45357983dc61d231;

    // 0x180bce44f: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3595;

    // 0x180bce543: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v2906;

    // 0x180bce55a: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3926;

    // 0x180bce5aa: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd24808d2533a6534;

    // 0x180bce5be: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4035;

    // 0x180bce5f7: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3943;

    // 0x180bce60f: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4150;

    // 0x180bce619: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4173;

    // 0x180bce61d: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x180bce62a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4205;

    // 0x180bce63b: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x1e;
    *(uint8_t*)0x7fff001fed3e = 0x3b;
    *(uint8_t*)0x7fff001fed3d = 0xa5;
    *(uint8_t*)0x7fff001fed3c = 0x6a;
    *(uint8_t*)0x7fff001fed3b = 0x74;
    *(uint8_t*)0x7fff001fed3a = 0x61;
    *(uint8_t*)0x7fff001fed39 = 0x85;
    *(uint64_t*)0x7fff001fed38 = v4226;

    // 0x180bce649: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v4244;

    // 0x180bce656: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xe1;
    *(uint8_t*)0x7fff001fecfe = 0xc3;
    *(uint8_t*)0x7fff001fecfd = 0xda;
    *(uint8_t*)0x7fff001fecfc = 0x96;
    *(uint8_t*)0x7fff001fecfb = 0x8b;
    *(uint8_t*)0x7fff001fecfa = 0x7e;
    *(uint8_t*)0x7fff001fecf9 = 0x8a;
    *(uint64_t*)0x7fff001fecf8 = v4267;

    // 0x180bce664: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t172;
    *(uint8_t*)0x7fff001fed36 = t173;
    *(uint8_t*)0x7fff001fed35 = t174;
    *(uint8_t*)0x7fff001fed34 = t175;
    *(uint8_t*)0x7fff001fed33 = t176;
    *(uint8_t*)0x7fff001fed32 = t177;
    *(uint8_t*)0x7fff001fed31 = t178;
    *(uint64_t*)0x7fff001fed30 = v4288;

    // 0x180bce675: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t179;
    *(uint8_t*)0x7fff001fed2e = t180;
    *(uint8_t*)0x7fff001fed2d = t181;
    *(uint8_t*)0x7fff001fed2c = t182;
    *(uint8_t*)0x7fff001fed2b = t183;
    *(uint8_t*)0x7fff001fed2a = t184;
    *(uint8_t*)0x7fff001fed29 = t185;
    *(uint64_t*)0x7fff001fed28 = v4309;

    // 0x180bce689: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xa9;
    *(uint8_t*)0x7fff001fed0e = 0x89;
    *(uint8_t*)0x7fff001fed0d = 0xf6;
    *(uint8_t*)0x7fff001fed0c = 0xe4;
    *(uint8_t*)0x7fff001fed0b = 0x4a;
    *(uint8_t*)0x7fff001fed0a = 0x7b;
    *(uint8_t*)0x7fff001fed09 = 0xcc;
    *(uint64_t*)0x7fff001fed08 = v4330;

    // 0x180bce693: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x56;
    *(uint8_t*)0x7fff001fed16 = 0x75;
    *(uint8_t*)0x7fff001fed15 = 0x89;
    *(uint8_t*)0x7fff001fed14 = 0x1c;
    *(uint8_t*)0x7fff001fed13 = 0xb5;
    *(uint8_t*)0x7fff001fed12 = 0x64;
    *(uint8_t*)0x7fff001fed11 = 0x43;
    *(uint64_t*)0x7fff001fed10 = v4348;

    // 0x180bce6a7: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x7c;
    *(uint8_t*)0x7fff001fed1e = 0xca;
    *(uint8_t*)0x7fff001fed1d = 0xe0;
    *(uint8_t*)0x7fff001fed1c = 0x88;
    *(uint8_t*)0x7fff001fed1b = 0x88;
    *(uint8_t*)0x7fff001fed1a = 0xc2;
    *(uint8_t*)0x7fff001fed19 = 0xec;
    *(uint64_t*)0x7fff001fed18 = v4369;

    // 0x180bce6b8: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t186;
    *(uint8_t*)0x7fff001fed26 = t187;
    *(uint8_t*)0x7fff001fed25 = t188;
    *(uint8_t*)0x7fff001fed24 = t189;
    *(uint8_t*)0x7fff001fed23 = t190;
    *(uint8_t*)0x7fff001fed22 = t191;
    *(uint8_t*)0x7fff001fed21 = t192;
    *(uint64_t*)0x7fff001fed20 = v4390;

    // 0x180bce6c3: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t193;
    *(uint8_t*)0x7fff001fede6 = t194;
    *(uint8_t*)0x7fff001fede5 = t195;
    *(uint8_t*)0x7fff001fede4 = t196;
    *(uint8_t*)0x7fff001fede3 = t197;
    *(uint8_t*)0x7fff001fede2 = t198;
    *(uint8_t*)0x7fff001fede1 = t199;
    *(uint64_t*)0x7fff001fede0 = v4409;

    // 0x180bce6cb: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t200;
    *(uint8_t*)0x7fff001fed9e = t201;
    *(uint8_t*)0x7fff001fed9d = t202;
    *(uint8_t*)0x7fff001fed9c = t203;
    *(uint8_t*)0x7fff001fed9b = t204;
    *(uint8_t*)0x7fff001fed9a = t205;
    *(uint8_t*)0x7fff001fed99 = t206;
    *(uint64_t*)0x7fff001fed98 = v4422;

    // 0x180bce6dd: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t207;
    *(uint8_t*)0x7fff001fed5e = t208;
    *(uint8_t*)0x7fff001fed5d = t209;
    *(uint8_t*)0x7fff001fed5c = t210;
    *(uint8_t*)0x7fff001fed5b = t211;
    *(uint8_t*)0x7fff001fed5a = t212;
    *(uint8_t*)0x7fff001fed59 = t213;
    *(uint64_t*)0x7fff001fed58 = v4437;

    // 0x180bce6eb: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t214;
    *(uint8_t*)0x7fff001fed96 = t215;
    *(uint8_t*)0x7fff001fed95 = t216;
    *(uint8_t*)0x7fff001fed94 = t217;
    *(uint8_t*)0x7fff001fed93 = t218;
    *(uint8_t*)0x7fff001fed92 = t219;
    *(uint8_t*)0x7fff001fed91 = t220;
    *(uint64_t*)0x7fff001fed90 = v4450;

    // 0x180bce6f9: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t221;
    *(uint8_t*)0x7fff001fedce = t222;
    *(uint8_t*)0x7fff001fedcd = t223;
    *(uint8_t*)0x7fff001fedcc = t224;
    *(uint8_t*)0x7fff001fedcb = t225;
    *(uint8_t*)0x7fff001fedca = t226;
    *(uint8_t*)0x7fff001fedc9 = t227;
    *(uint64_t*)0x7fff001fedc8 = v4463;

    // 0x180bce704: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x4;
    *(uint64_t*)0x7fff001fedc0 = v4476;

    // 0x180bce70f: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t228;
    *(uint8_t*)0x7fff001feda6 = t229;
    *(uint8_t*)0x7fff001feda5 = t230;
    *(uint8_t*)0x7fff001feda4 = t231;
    *(uint8_t*)0x7fff001feda3 = t232;
    *(uint8_t*)0x7fff001feda2 = t233;
    *(uint8_t*)0x7fff001feda1 = t234;
    *(uint64_t*)0x7fff001feda0 = v4489;

    // 0x180bce73d: cmp r9d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bce75c: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bce78b: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bce7d3: mov qword ptr [r10 + rdx], r8
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0xa;
    *(uint64_t*)0x18 = v4718;

    // 0x180bce7f1: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x38;
    *(uint8_t*)0x7fff001fed56 = 0x70;
    *(uint8_t*)0x7fff001fed55 = 0x9b;
    *(uint8_t*)0x7fff001fed54 = 0xfa;
    *(uint8_t*)0x7fff001fed53 = 0x3b;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xd5;
    *(uint64_t*)0x7fff001fed50 = v4754;

    // 0x180bce802: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x7 = 0x38;
    *(uint8_t*)0x6 = 0x70;
    *(uint8_t*)0x5 = 0x9b;
    *(uint8_t*)0x4 = 0xfa;
    *(uint8_t*)0x3 = 0x3b;
    *(uint8_t*)0x2 = 0xff;
    *(uint8_t*)0x1 = 0xd5;
    *(uint64_t*)0x0 = v4754;

    // 0x180bce83d: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xed;
    *(uint8_t*)0x7fff001fed66 = 0xb0;
    *(uint8_t*)0x7fff001fed65 = 0xaf;
    *(uint8_t*)0x7fff001fed64 = 0xb7;
    *(uint8_t*)0x7fff001fed63 = 0x5a;
    *(uint8_t*)0x7fff001fed62 = 0xe1;
    *(uint8_t*)0x7fff001fed61 = 0x33;
    *(uint64_t*)0x7fff001fed60 = v4843;

    // 0x180bce851: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x180320b0f = 0x0;
    *(uint8_t*)0x180320b0e = 0x0;
    *(uint8_t*)0x180320b0d = 0x0;
    *(uint8_t*)0x180320b0c = 0x0;
    *(uint8_t*)0x180320b0b = 0x4a;
    *(uint8_t*)0x180320b0a = 0x5b;
    *(uint8_t*)0x180320b09 = 0xeb;
    *(uint64_t*)0x180320b08 = v4863;

    // 0x180bce86c: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x838780cf809aaf0d;

    // 0x180bce8dd: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v4435;

    // 0x180bce8fe: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2807;

    // 0x180bce926: mov qword ptr [r9 + r8], r10
    *(uint8_t*)0x180320b17 = 0x0;
    *(uint8_t*)0x180320b16 = 0x0;
    *(uint8_t*)0x180320b15 = 0x0;
    *(uint8_t*)0x180320b14 = 0x0;
    *(uint8_t*)0x180320b13 = 0x1e;
    *(uint8_t*)0x180320b12 = 0x8;
    *(uint8_t*)0x180320b11 = 0xbf;
    *(uint64_t*)0x180320b10 = v5091;

    // 0x180bce96b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5174;

    // 0x180bce98c: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0xec;
    *(uint8_t*)0x7fff001fedae = 0xf9;
    *(uint8_t*)0x7fff001fedad = 0xd6;
    *(uint8_t*)0x7fff001fedac = 0xe7;
    *(uint8_t*)0x7fff001fedab = 0x28;
    *(uint8_t*)0x7fff001fedaa = 0x9f;
    *(uint8_t*)0x7fff001feda9 = 0xf7;
    *(uint64_t*)0x7fff001feda8 = v2809;

    // 0x180bce9ab: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v5243;

    // 0x180bce9ba: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t235;
    *(uint8_t*)0x7fff001fedce = t236;
    *(uint8_t*)0x7fff001fedcd = t237;
    *(uint8_t*)0x7fff001fedcc = t238;
    *(uint8_t*)0x7fff001fedcb = t239;
    *(uint8_t*)0x7fff001fedca = t240;
    *(uint8_t*)0x7fff001fedc9 = t241;
    *(uint64_t*)0x7fff001fedc8 = v5265;

    // 0x180bce9cd: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t242;
    *(uint8_t*)0x7fff001fedde = t243;
    *(uint8_t*)0x7fff001feddd = t244;
    *(uint8_t*)0x7fff001feddc = t245;
    *(uint8_t*)0x7fff001feddb = t246;
    *(uint8_t*)0x7fff001fedda = t247;
    *(uint8_t*)0x7fff001fedd9 = t248;
    *(uint64_t*)0x7fff001fedd8 = v5292;

    // 0x180bce9dc: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t249;
    *(uint8_t*)0x7fff001fed7e = t250;
    *(uint8_t*)0x7fff001fed7d = t251;
    *(uint8_t*)0x7fff001fed7c = t252;
    *(uint8_t*)0x7fff001fed7b = t253;
    *(uint8_t*)0x7fff001fed7a = t254;
    *(uint8_t*)0x7fff001fed79 = t255;
    *(uint64_t*)0x7fff001fed78 = v5315;

    // 0x180bce9e6: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t256;
    *(uint8_t*)0x7fff001fed86 = t257;
    *(uint8_t*)0x7fff001fed85 = t258;
    *(uint8_t*)0x7fff001fed84 = t259;
    *(uint8_t*)0x7fff001fed83 = t260;
    *(uint8_t*)0x7fff001fed82 = t261;
    *(uint8_t*)0x7fff001fed81 = t262;
    *(uint64_t*)0x7fff001fed80 = v5330;

    // 0x180bce9f0: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t263;
    *(uint8_t*)0x7fff001fee26 = t264;
    *(uint8_t*)0x7fff001fee25 = t265;
    *(uint8_t*)0x7fff001fee24 = t266;
    *(uint8_t*)0x7fff001fee23 = t267;
    *(uint8_t*)0x7fff001fee22 = t268;
    *(uint8_t*)0x7fff001fee21 = t269;
    *(uint64_t*)0x7fff001fee20 = v5349;

    // 0x180bce9fe: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t270;
    *(uint8_t*)0x7fff001fede6 = t271;
    *(uint8_t*)0x7fff001fede5 = t272;
    *(uint8_t*)0x7fff001fede4 = t273;
    *(uint8_t*)0x7fff001fede3 = t274;
    *(uint8_t*)0x7fff001fede2 = t275;
    *(uint8_t*)0x7fff001fede1 = t276;
    *(uint64_t*)0x7fff001fede0 = v5378;

    // 0x180bceb0c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xff336fa8344b50fe;

    // 0x180bceb83: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xb4;
    *(uint8_t*)0x7fff001fee0e = 0x5f;
    *(uint8_t*)0x7fff001fee0d = 0x16;
    *(uint8_t*)0x7fff001fee0c = 0xa2;
    *(uint8_t*)0x7fff001fee0b = 0xc2;
    *(uint8_t*)0x7fff001fee0a = 0xd;
    *(uint8_t*)0x7fff001fee09 = 0x46;
    *(uint64_t*)0x7fff001fee08 = v5839;

    // 0x180bcebe0: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x57;
    *(uint8_t*)0x7fff001fee1e = 0x1a;
    *(uint8_t*)0x7fff001fee1d = 0x48;
    *(uint8_t*)0x7fff001fee1c = 0xb3;
    *(uint8_t*)0x7fff001fee1b = 0x17;
    *(uint8_t*)0x7fff001fee1a = 0x8f;
    *(uint8_t*)0x7fff001fee19 = 0xe;
    *(uint64_t*)0x7fff001fee18 = v5938;

    // 0x180bcebf9: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5971;

    // 0x180bcec18: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x99;
    *(uint8_t*)0x7fff001fedee = 0xf7;
    *(uint8_t*)0x7fff001feded = 0x49;
    *(uint8_t*)0x7fff001fedec = 0x50;
    *(uint8_t*)0x7fff001fedeb = 0x67;
    *(uint8_t*)0x7fff001fedea = 0xff;
    *(uint8_t*)0x7fff001fede9 = 0xa1;
    *(uint64_t*)0x7fff001fede8 = v6006;

    // 0x180bcec37: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6041;

    // 0x180bcec4f: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x4a;
    *(uint8_t*)0x7fff001fedfe = 0x26;
    *(uint8_t*)0x7fff001fedfd = 0xb3;
    *(uint8_t*)0x7fff001fedfc = 0x4a;
    *(uint8_t*)0x7fff001fedfb = 0x90;
    *(uint8_t*)0x7fff001fedfa = 0xc9;
    *(uint8_t*)0x7fff001fedf9 = 0xf7;
    *(uint64_t*)0x7fff001fedf8 = v6074;

    // 0x180bcec67: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6107;

    // 0x180bcecaa: mov qword ptr [rbx], r15
    *(uint8_t*)0x7fff001fee47 = 0xb4;
    *(uint8_t*)0x7fff001fee46 = 0x5f;
    *(uint8_t*)0x7fff001fee45 = 0x16;
    *(uint8_t*)0x7fff001fee44 = 0xa2;
    *(uint8_t*)0x7fff001fee43 = 0xc2;
    *(uint8_t*)0x7fff001fee42 = 0xd;
    *(uint8_t*)0x7fff001fee41 = 0x46;
    *(uint64_t*)0x7fff001fee40 = v5847;

    // 0x180bcecad: mov qword ptr [rbx + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t277;
    *(uint8_t*)0x7fff001fee7e = t278;
    *(uint8_t*)0x7fff001fee7d = t279;
    *(uint8_t*)0x7fff001fee7c = t280;
    *(uint8_t*)0x7fff001fee7b = t281;
    *(uint8_t*)0x7fff001fee7a = t282;
    *(uint8_t*)0x7fff001fee79 = t283;
    *(uint64_t*)0x7fff001fee78 = v6219;

    // 0x180bced55: mov qword ptr [rbx + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t284;
    *(uint8_t*)0x7fff001feebe = t285;
    *(uint8_t*)0x7fff001feebd = t286;
    *(uint8_t*)0x7fff001feebc = t287;
    *(uint8_t*)0x7fff001feebb = t288;
    *(uint8_t*)0x7fff001feeba = t289;
    *(uint8_t*)0x7fff001feeb9 = t290;
    *(uint64_t*)0x7fff001feeb8 = v6454;

    // 0x180bcee0b: mov qword ptr [rbx + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x4a;
    *(uint8_t*)0x7fff001feec2 = 0x5b;
    *(uint8_t*)0x7fff001feec1 = 0xeb;
    *(uint64_t*)0x7fff001feec0 = v6680;

    // 0x180bcee21: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6709;

    // 0x180bcee52: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t291;
    *(uint8_t*)0x7fff001fee26 = t292;
    *(uint8_t*)0x7fff001fee25 = t293;
    *(uint8_t*)0x7fff001fee24 = t294;
    *(uint8_t*)0x7fff001fee23 = t295;
    *(uint8_t*)0x7fff001fee22 = t296;
    *(uint8_t*)0x7fff001fee21 = t297;
    *(uint64_t*)0x7fff001fee20 = v6765;

    // 0x180bceea0: mov qword ptr [rbx + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t298;
    *(uint8_t*)0x7fff001feee6 = t299;
    *(uint8_t*)0x7fff001feee5 = t300;
    *(uint8_t*)0x7fff001feee4 = t301;
    *(uint8_t*)0x7fff001feee3 = t302;
    *(uint8_t*)0x7fff001feee2 = t303;
    *(uint8_t*)0x7fff001feee1 = t304;
    *(uint64_t*)0x7fff001feee0 = v6881;

    // 0x180bceebc: mov qword ptr [rbx + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t305;
    *(uint8_t*)0x7fff001fef0e = t306;
    *(uint8_t*)0x7fff001fef0d = t307;
    *(uint8_t*)0x7fff001fef0c = t308;
    *(uint8_t*)0x7fff001fef0b = t309;
    *(uint8_t*)0x7fff001fef0a = t310;
    *(uint8_t*)0x7fff001fef09 = t311;
    *(uint64_t*)0x7fff001fef08 = v6926;

    // 0x180bcef00: mov qword ptr [rbx + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t312;
    *(uint8_t*)0x7fff001fef36 = t313;
    *(uint8_t*)0x7fff001fef35 = t314;
    *(uint8_t*)0x7fff001fef34 = t315;
    *(uint8_t*)0x7fff001fef33 = t316;
    *(uint8_t*)0x7fff001fef32 = t317;
    *(uint8_t*)0x7fff001fef31 = t318;
    *(uint64_t*)0x7fff001fef30 = v7019;

    // 0x180bcef0a: mov qword ptr [rbx + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x38;
    *(uint8_t*)0x7fff001fefb6 = 0x70;
    *(uint8_t*)0x7fff001fefb5 = 0x9b;
    *(uint8_t*)0x7fff001fefb4 = 0xfa;
    *(uint8_t*)0x7fff001fefb3 = 0x3b;
    *(uint8_t*)0x7fff001fefb2 = 0xff;
    *(uint8_t*)0x7fff001fefb1 = 0xd5;
    *(uint64_t*)0x7fff001fefb0 = v7038;

    // 0x18039259e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x25;
    *(uint64_t*)0x7fff001fee38 = 0x1803925a3;

    // 0x1803925ab: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x25;
    *(uint64_t*)0x7fff001feff8 = 0x1803925b0;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t319;
    *(uint8_t*)0x7fff001feff6 = t320;
    *(uint8_t*)0x7fff001feff5 = t321;
    *(uint8_t*)0x7fff001feff4 = t322;
    *(uint8_t*)0x7fff001feff3 = t323;
    *(uint8_t*)0x7fff001feff2 = t324;
    *(uint8_t*)0x7fff001feff1 = t325;
    *(uint64_t*)0x7fff001feff0 = v7207;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t326;
    *(uint8_t*)0x7fff001fefee = t327;
    *(uint8_t*)0x7fff001fefed = t328;
    *(uint8_t*)0x7fff001fefec = t329;
    *(uint8_t*)0x7fff001fefeb = t330;
    *(uint8_t*)0x7fff001fefea = t331;
    *(uint8_t*)0x7fff001fefe9 = t332;
    *(uint64_t*)0x7fff001fefe8 = v7165;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t333;
    *(uint8_t*)0x7fff001fefe6 = t334;
    *(uint8_t*)0x7fff001fefe5 = t335;
    *(uint8_t*)0x7fff001fefe4 = t336;
    *(uint8_t*)0x7fff001fefe3 = t337;
    *(uint8_t*)0x7fff001fefe2 = t338;
    *(uint8_t*)0x7fff001fefe1 = t339;
    *(uint64_t*)0x7fff001fefe0 = v7199;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7193;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t340;
```
