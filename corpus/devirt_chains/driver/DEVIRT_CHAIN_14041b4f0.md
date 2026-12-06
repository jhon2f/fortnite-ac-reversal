# Devirtualized pseudocode — chain driver_14041b4f0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041b4f0` |
| seed | `0xcaa64f401045f9c` |
| insns_emulated | `3677` |
| expected_insns | `1029` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x515a08d09627b7a0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 983 |
| raw mem_writes | 6217 |
| stmts after lifting | 2112 |
| constant-only writes before fold | 1341 |
| constant-only writes after fold  | 1341 |
| byte-stores coalesced | 98 |
| stmts killed by DCE | 730 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.59 |

## Final register state (meta.final_regs)

```
   rax = 0x515a08d09627a36c
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x515a08d09627b7a2
```

## CSE common sub-expressions

```
    t1 = (v4456 & v4454)
    t2 = (0x158 + v4308)
    t3 = (v4465 & v4454)
    t4 = (v4308 >> 0x23)
    t5 = zext<?>(v4489)
    t6 = (v4490 << 0x23)
    t7 = (v4498 | v4467)
    t8 = (v4512 - v4505)
    t9 = (v5819 ^ v5815)
   t10 = (v5821 * v5815)
   t11 = (v5832 >> 0x3c)
   t12 = (v5841 >> 0x20)
   t13 = (v5843 >> (zext<64>(extract<7:0>(v5834)) & 0x3f))
   t14 = (v5850 ^ v5828)
   t15 = (v5867 * v5815)
   t16 = (v5880 ^ v5878)
   t17 = (v5882 * v5878)
   t18 = (v5893 >> 0x3c)
   t19 = (v5902 >> 0x20)
   t20 = (v5904 >> (zext<64>(extract<7:0>(v5895)) & 0x3f))
   t21 = (v5911 ^ v5889)
   t22 = (v5918 * v5878)
   t23 = (v5925 ^ v5874)
   t24 = (v5936 ^ v5929)
   t25 = (v5947 ^ v5945)
   t26 = (v5949 * v5945)
   t27 = (v5960 >> 0x3c)
   t28 = (v5969 >> 0x20)
   t29 = (v5971 >> (zext<64>(extract<7:0>(v5962)) & 0x3f))
   t30 = (v5978 ^ v5956)
   t31 = (v5985 * v5945)
   t32 = (v5992 ^ v5874)
   t33 = (v6005 ^ v6003)
   t34 = (v6007 * v6003)
   t35 = (v6018 >> 0x3c)
   t36 = (v6027 >> 0x20)
   t37 = (v6029 >> (zext<64>(extract<7:0>(v6020)) & 0x3f))
   t38 = (v6043 ^ v5996)
   t39 = (v6045 | v5938)
   t40 = (v6036 ^ v6014)
   t41 = (v6059 * v6003)
   t42 = (v6066 ^ v5874)
   t43 = (v6077 ^ v6070)
   t44 = concat(extract<63:8>(v6014), 0x0)
   t45 = (v6079 | v6052)
   t46 = concat(0x0, ((v6186 == 1) ? 0x1 : 0x0))
   t47 = (v6192 ^ v6190)
   t48 = (v6194 * v6190)
   t49 = (v6205 >> 0x3c)
   t50 = (v6214 >> 0x20)
   t51 = (v6216 >> (zext<64>(extract<7:0>(v6207)) & 0x3f))
   t52 = (v6223 ^ v6201)
   t53 = (v6230 * v6190)
   t54 = (v6237 ^ v5874)
   t55 = (v6259 - v5447)
   t56 = (v6261 - v5551)
   t57 = (v6277 - v6170)
   t58 = (v6293 + v6285)
   t59 = zext<?>(v6329)
   t60 = (v6295 * v6330)
   t61 = (v6321 + v6337)
   t62 = concat(extract<63:8>(v6343), 0x0)
   t63 = concat(extract<63:8>(v6337), 0x0)
   t64 = concat(extract<63:8>(v6337), 0x42)
   t65 = (v6398 - v5817)
   t66 = (v6462 * v6400)
   t67 = (v6482 + v5817)
   t68 = (v6706 | v6469)
   t69 = (v6708 | v6699)
   t70 = (v6722 * v6715)
   t71 = (v6730 + v6681)
   t72 = concat(extract<63:8>(v6486), 0x1)
   t73 = concat(extract<63:8>(v6486), 0x0)
   t74 = (v6815 * v6835)
   t75 = (v6842 + v4380)
   t76 = (v7090 * v6341)
   t77 = (v7098 + v7082)
   t78 = (v7121 * v6835)
   t79 = (v7127 + v7123)
   t80 = (v7129 * v4256)
   t81 = (v7156 - v7163)
   t82 = (v7173 + v7165)
   t83 = (v7163 + v7183)
   t84 = (v7197 - v7187)
   t85 = (v7212 + v7204)
   t86 = -(v7234)
   t87 = (v7242 * v6715)
   t88 = (v7250 + v7226)
   t89 = zext<?>(v7500)
   t90 = (v7531 * v7501)
   t91 = extract<127:64>((0x607221eab3cec8ee * zext<?>(v7501)))
   t92 = (v7551 + v7423)
   t93 = ((v7556 + v7431) + zext<?>(v7565))
   t94 = (v7658 - v7628)
   t95 = (v7682 + v7680)
   t96 = (v7684 * v7498)
   t97 = (v7702 + v7710)
   t98 = (v7902 * v7714)
   t99 = (v7954 + v7910)
  t100 = (v7970 + v7962)
  t101 = (v7972 + v6343)
  t102 = zext<?>(v8068)
  t103 = extract<63:56>(v2048)
  t104 = extract<55:48>(v2048)
  t105 = extract<47:40>(v2048)
  t106 = extract<39:32>(v2048)
  t107 = extract<31:24>(v2048)
  t108 = extract<23:16>(v2048)
  t109 = extract<15:8>(v2048)
  t110 = extract<63:56>(v2050)
  t111 = extract<55:48>(v2050)
  t112 = extract<47:40>(v2050)
  t113 = extract<39:32>(v2050)
  t114 = extract<31:24>(v2050)
  t115 = extract<23:16>(v2050)
  t116 = extract<15:8>(v2050)
  t117 = extract<63:56>(v2054)
  t118 = extract<55:48>(v2054)
  t119 = extract<47:40>(v2054)
  t120 = extract<39:32>(v2054)
  t121 = extract<31:24>(v2054)
  t122 = extract<23:16>(v2054)
  t123 = extract<15:8>(v2054)
  t124 = extract<63:56>(v2058)
  t125 = extract<55:48>(v2058)
  t126 = extract<47:40>(v2058)
  t127 = extract<39:32>(v2058)
  t128 = extract<31:24>(v2058)
  t129 = extract<23:16>(v2058)
  t130 = extract<15:8>(v2058)
  t131 = extract<63:56>(v2056)
  t132 = extract<55:48>(v2056)
  t133 = extract<47:40>(v2056)
  t134 = extract<39:32>(v2056)
  t135 = extract<31:24>(v2056)
  t136 = extract<23:16>(v2056)
  t137 = extract<15:8>(v2056)
  t138 = extract<63:56>(v2051)
  t139 = extract<55:48>(v2051)
  t140 = extract<47:40>(v2051)
  t141 = extract<39:32>(v2051)
  t142 = extract<31:24>(v2051)
  t143 = extract<23:16>(v2051)
  t144 = extract<15:8>(v2051)
  t145 = extract<63:56>(v2053)
  t146 = extract<55:48>(v2053)
  t147 = extract<47:40>(v2053)
  t148 = extract<39:32>(v2053)
  t149 = extract<31:24>(v2053)
  t150 = extract<23:16>(v2053)
  t151 = extract<15:8>(v2053)
  t152 = extract<63:56>(v2055)
  t153 = extract<55:48>(v2055)
  t154 = extract<47:40>(v2055)
  t155 = extract<39:32>(v2055)
  t156 = extract<31:24>(v2055)
  t157 = extract<23:16>(v2055)
  t158 = extract<15:8>(v2055)
  t159 = extract<63:56>(v2057)
  t160 = extract<55:48>(v2057)
  t161 = extract<47:40>(v2057)
  t162 = extract<39:32>(v2057)
  t163 = extract<31:24>(v2057)
  t164 = extract<23:16>(v2057)
  t165 = extract<15:8>(v2057)
  t166 = extract<63:56>(v2403)
  t167 = extract<55:48>(v2403)
  t168 = extract<47:40>(v2403)
  t169 = extract<39:32>(v2403)
  t170 = extract<31:24>(v2403)
  t171 = extract<23:16>(v2403)
  t172 = extract<15:8>(v2403)
  t173 = extract<63:56>(v2059)
  t174 = extract<55:48>(v2059)
  t175 = extract<47:40>(v2059)
  t176 = extract<39:32>(v2059)
  t177 = extract<31:24>(v2059)
  t178 = extract<23:16>(v2059)
  t179 = extract<15:8>(v2059)
  t180 = extract<63:56>(v2049)
  t181 = extract<55:48>(v2049)
  t182 = extract<47:40>(v2049)
  t183 = extract<39:32>(v2049)
  t184 = extract<31:24>(v2049)
  t185 = extract<23:16>(v2049)
  t186 = extract<15:8>(v2049)
  t187 = extract<63:56>(v4204)
  t188 = extract<55:48>(v4204)
  t189 = extract<47:40>(v4204)
  t190 = extract<39:32>(v4204)
  t191 = extract<31:24>(v4204)
  t192 = extract<23:16>(v4204)
  t193 = extract<15:8>(v4204)
  t194 = extract<63:56>(v4230)
  t195 = extract<55:48>(v4230)
  t196 = extract<47:40>(v4230)
  t197 = extract<39:32>(v4230)
  t198 = extract<31:24>(v4230)
  t199 = extract<23:16>(v4230)
  t200 = extract<15:8>(v4230)
  t201 = extract<63:56>(v4256)
  t202 = extract<55:48>(v4256)
  t203 = extract<47:40>(v4256)
  t204 = extract<39:32>(v4256)
  t205 = extract<31:24>(v4256)
  t206 = extract<23:16>(v4256)
  t207 = extract<15:8>(v4256)
  t208 = extract<63:56>(v4269)
  t209 = extract<55:48>(v4269)
  t210 = extract<47:40>(v4269)
  t211 = extract<39:32>(v4269)
  t212 = extract<31:24>(v4269)
  t213 = extract<23:16>(v4269)
  t214 = extract<15:8>(v4269)
  t215 = (v4467 - v4458)
  t216 = (extract<31:0>(v4474) + zext<?>(v4483))
  t217 = extract<63:56>(v6241)
  t218 = extract<55:48>(v6241)
  t219 = extract<47:40>(v6241)
  t220 = extract<39:32>(v6241)
  t221 = extract<31:24>(v6241)
  t222 = extract<23:16>(v6241)
  t223 = extract<15:8>(v6241)
  t224 = (extract<31:0>(v6188) & 0x1)
  t225 = extract<63:56>(v6343)
  t226 = extract<55:48>(v6343)
  t227 = extract<47:40>(v6343)
  t228 = extract<39:32>(v6343)
  t229 = extract<31:24>(v6343)
  t230 = extract<23:16>(v6343)
  t231 = extract<15:8>(v6343)
  t232 = extract<63:56>(v6341)
  t233 = extract<55:48>(v6341)
  t234 = extract<47:40>(v6341)
  t235 = extract<39:32>(v6341)
  t236 = extract<31:24>(v6329)
  t237 = extract<23:16>(v6329)
  t238 = extract<15:8>(v6329)
  t239 = extract<63:56>(v6769)
  t240 = extract<55:48>(v6769)
  t241 = extract<47:40>(v6769)
  t242 = extract<39:32>(v6769)
  t243 = extract<31:24>(v6769)
  t244 = extract<23:16>(v6769)
  t245 = extract<15:8>(v6769)
  t246 = extract<63:56>(v6486)
  t247 = extract<55:48>(v6486)
  t248 = extract<47:40>(v6486)
  t249 = extract<39:32>(v6486)
  t250 = extract<31:24>(v6486)
  t251 = extract<23:16>(v6486)
  t252 = extract<15:8>(v6486)
  t253 = extract<63:56>(v6734)
  t254 = extract<55:48>(v6734)
  t255 = extract<47:40>(v6734)
  t256 = extract<39:32>(v6734)
  t257 = extract<31:24>(v6734)
  t258 = extract<23:16>(v6734)
  t259 = extract<15:8>(v6734)
  t260 = extract<63:56>(v6846)
  t261 = extract<55:48>(v6846)
  t262 = extract<47:40>(v6846)
  t263 = extract<39:32>(v6846)
  t264 = extract<31:24>(v6846)
  t265 = extract<23:16>(v6846)
  t266 = extract<15:8>(v6846)
  t267 = extract<63:56>(v7102)
  t268 = extract<55:48>(v7102)
  t269 = extract<47:40>(v7102)
  t270 = extract<39:32>(v7102)
  t271 = extract<31:24>(v7102)
  t272 = extract<23:16>(v7102)
  t273 = extract<15:8>(v7102)
  t274 = extract<63:56>(v7137)
  t275 = extract<55:48>(v7137)
  t276 = extract<47:40>(v7137)
  t277 = extract<39:32>(v7137)
  t278 = extract<31:24>(v7137)
  t279 = extract<23:16>(v7137)
  t280 = extract<15:8>(v7137)
  t281 = extract<63:56>(v7254)
  t282 = extract<55:48>(v7254)
  t283 = extract<47:40>(v7254)
  t284 = extract<39:32>(v7254)
  t285 = extract<31:24>(v7254)
  t286 = extract<23:16>(v7254)
  t287 = extract<15:8>(v7254)
  t288 = (0x1 | v6329)
  t289 = extract<63:56>(v7563)
  t290 = extract<55:48>(v7563)
  t291 = extract<47:40>(v7563)
  t292 = extract<39:32>(v7563)
  t293 = extract<31:24>(v7563)
  t294 = extract<23:16>(v7563)
  t295 = extract<15:8>(v7563)
  t296 = extract<63:56>(v7571)
  t297 = extract<55:48>(v7571)
  t298 = extract<47:40>(v7571)
  t299 = extract<39:32>(v7571)
  t300 = extract<31:24>(v7571)
  t301 = extract<23:16>(v7571)
  t302 = extract<15:8>(v7571)
  t303 = extract<63:56>(v7716)
  t304 = extract<55:48>(v7716)
  t305 = extract<47:40>(v7716)
  t306 = extract<39:32>(v7716)
  t307 = extract<31:24>(v7716)
  t308 = extract<23:16>(v7716)
  t309 = extract<15:8>(v7716)
  t310 = concat(v7591, v7592, v7593, v7594, v7595, v7596, v7597, v7598, v7580, v7581, v7582, v7583, v7584, v7585, v7586, v7587)
  t311 = extract<7:0>(v8046)
  t312 = (0x2 * extract<7:0>(v8046))
  t313 = (0x3 * extract<7:0>(v8046))
  t314 = (0x4 * extract<7:0>(v8046))
  t315 = (0x5 * extract<7:0>(v8046))
  t316 = (0x6 * extract<7:0>(v8046))
  t317 = (0x7 * extract<7:0>(v8046))
  t318 = (0x8 * extract<7:0>(v8046))
  t319 = (0x9 * extract<7:0>(v8046))
  t320 = (0xa * extract<7:0>(v8046))
  t321 = (0xb * extract<7:0>(v8046))
  t322 = (0xc * extract<7:0>(v8046))
  t323 = (0xd * extract<7:0>(v8046))
  t324 = (0xe * extract<7:0>(v8046))
  t325 = (0xf * extract<7:0>(v8046))
  t326 = (0x10 * extract<7:0>(v8046))
  t327 = (0x11 * extract<7:0>(v8046))
  t328 = (0x12 * extract<7:0>(v8046))
  t329 = (0x13 * extract<7:0>(v8046))
  t330 = (0x14 * extract<7:0>(v8046))
  t331 = (0x15 * extract<7:0>(v8046))
  t332 = (0x16 * extract<7:0>(v8046))
  t333 = (0x17 * extract<7:0>(v8046))
  t334 = (0x18 * extract<7:0>(v8046))
  t335 = (0x19 * extract<7:0>(v8046))
  t336 = (0x1a * extract<7:0>(v8046))
  t337 = (0x1b * extract<7:0>(v8046))
  t338 = (0x1c * extract<7:0>(v8046))
  t339 = (0x1d * extract<7:0>(v8046))
  t340 = (0x1e * extract<7:0>(v8046))
  t341 = (0x1f * extract<7:0>(v8046))
  t342 = (0x20 * extract<7:0>(v8046))
  t343 = (0x21 * extract<7:0>(v8046))
  t344 = (0x22 * extract<7:0>(v8046))
  t345 = (0x23 * extract<7:0>(v8046))
  t346 = (0x24 * extract<7:0>(v8046))
  t347 = (0x25 * extract<7:0>(v8046))
  t348 = (0x26 * extract<7:0>(v8046))
  t349 = (0x27 * extract<7:0>(v8046))
  t350 = (0x28 * extract<7:0>(v8046))
  t351 = (0x29 * extract<7:0>(v8046))
  t352 = (0x2a * extract<7:0>(v8046))
  t353 = (0x2b * extract<7:0>(v8046))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fc8615: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141366d81: mov rbp, rsp
    rbp = v2770;

    // 0x141366d8b: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x141366dc8: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141366dee: imul r11, rsi
    r11 = v2880;

    // 0x141366e39: imul rax, rdx
    rax = v2963;

    // 0x141366e64: mov rsi, rdx
    rsi = v3017;

    // 0x141366e8b: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x141366e93: imul rdx, rsi
    rdx = v3059;

    // 0x141366ea0: mov rcx, r15
    rcx = v3067;

    // 0x141366eb1: mov rax, rcx
    rax = v3099;

    // 0x141366eb7: mov rdi, rax
    rdi = v3110;

    // 0x141366eba: mov r8, rdx
    r8 = v3111;

    // 0x141366ec7: mov rax, r15
    rax = v3067;

    // 0x141366ee3: add rax, rdi
    rax = v3115;

    // 0x141366ef2: mov r8, rax
    r8 = v3149;

    // 0x141366ef8: add r8, r8
    r8 = v3169;

    // 0x141366efb: lea rcx, [rax + r9]
    rcx = v3165;

    // 0x141366eff: mov rdi, rcx
    rdi = v3184;

    // 0x141366f02: sub rcx, r8
    rcx = v3184;

    // 0x141366f05: mov r8, rax
    r8 = v3149;

    // 0x141366f53: mov rcx, r15
    rcx = v3067;

    // 0x141366f59: mov r13, rcx
    r13 = v3332;

    // 0x141366f5c: mov r14, rcx
    r14 = v3332;

    // 0x141366f6d: mov rcx, rax
    rcx = v3359;

    // 0x141366f82: mov rbx, r12
    rbx = v3383;

    // 0x141366f90: add rbx, r8
    rbx = v3396;

    // 0x141366f93: mov rsi, rbx
    rsi = v3400;

    // 0x141366f96: add rbx, rcx
    rbx = v3365;

    // 0x141366fb3: mov r9, rbx
    r9 = v3410;

    // 0x141366fb9: add r9, r9
    r9 = v3438;

    // 0x141366fbc: add rbx, rcx
    rbx = v3434;

    // 0x141366fbf: mov rdi, rbx
    rdi = v3453;

    // 0x141366fc2: sub rbx, r9
    rbx = v3453;

    // 0x141366fdc: mov r15, r14
    r15 = v3343;

    // 0x141367005: mov r10, rdx
    r10 = v3427;

    // 0x141367054: mov rsi, r14
    rsi = v3343;

    // 0x14136705b: mov rdi, r14
    rdi = v3343;

    // 0x14136706c: mov rax, rdi
    rax = v3724;

    // 0x141367072: mov r8, rax
    r8 = v3735;

    // 0x141367075: mov rcx, rdx
    rcx = v3736;

    // 0x141367081: mov rdi, rbx
    rdi = v3690;

    // 0x141367084: mov r14, qword ptr [rbp - 0x28]
    r14 = v2923;

    // 0x141367088: imul rdi, r14
    rdi = v3761;

    // 0x1413670a6: add rax, r8
    rax = v3740;

    // 0x1413670db: mov rcx, rax
    rcx = v3785;

    // 0x1413670e7: mov r12, rax
    r12 = v3785;

    // 0x14136711b: mov r9, rax
    r9 = v3785;

    // 0x141367188: mov rax, qword ptr [rbp - 0x30]
    rax = v3312;

    // 0x14136719a: add rcx, rax
    rcx = v4169;

    // 0x14136719d: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2673;

    // 0x1413671a4: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x1413671ae: mov rax, qword ptr [rdx + 8]
    rax = v2048;

    // 0x1413671c1: mov rax, qword ptr [rdx + 0x88]
    rax = v2058;

    // 0x1413671cf: mov rax, qword ptr [rdx + 0xc0]
    rax = v2390;

    // 0x1413671dd: mov rax, qword ptr [rdx + 0x100]
    rax = v2055;

    // 0x1413671eb: mov rax, qword ptr [rdx + 0x150]
    rax = v2403;

    // 0x141367215: mov rax, qword ptr [rdx + 0x170]
    rax = v2049;

    // 0x141367234: mov r12, qword ptr [rbp - 0x20]
    r12 = v2792;

    // 0x141367245: mov r8, qword ptr [rbp - 0x80]
    r8 = v2847;

    // 0x141367249: mov rcx, r8
    rcx = v4336;

    // 0x141367282: mov r15, r14
    r15 = v3763;

    // 0x14136728b: imul rdi, rcx
    rdi = v4370;

    // 0x1413672bc: mov rdi, rax
    rdi = v4308;

    // 0x1413672bf: and rdi, rdx
    rdi = t1;

    // 0x1413672c2: lea r8, [rax + 0x158]
    r8 = t2;

    // 0x1413672c9: and r8, rdx
    r8 = t3;

    // 0x1413672cc: shr rax, 0x23
    rax = t4;

    // 0x1413672d3: adc eax, 0
    rax = t5;

    // 0x1413672d6: shl rax, 0x23
    rax = t6;

    // 0x1413672da: or rax, r8
    rax = t7;

    // 0x1413672e4: sub r13, rax
    r13 = t8;

    // 0x1413672e7: imul r13, rcx
    r13 = v4514;

    // 0x1413672f5: mov r14, qword ptr [rbp - 0x10]
    r14 = v3343;

    // 0x1413672f9: mov r8, r14
    r8 = v4528;

    // 0x1413672fc: xor r8, rdx
    r8 = v4526;

    // 0x141367303: mov rcx, r8
    rcx = v4539;

    // 0x14136730a: mov rsi, r8
    rsi = v4539;

    // 0x14136731e: mov r10, r14
    r10 = v4528;

    // 0x141367321: xor r10, r9
    r10 = v4568;

    // 0x141367328: mov rcx, r10
    rcx = v4579;

    // 0x14136732f: mov rdi, r10
    rdi = v4579;

    // 0x141367351: mov r9, r14
    r9 = v4528;

    // 0x141367354: xor r9, r8
    r9 = v4630;

    // 0x14136735b: mov rcx, r9
    rcx = v4641;

    // 0x141367362: mov rdx, r9
    rdx = v4641;

    // 0x141367380: mov r9, r14
    r9 = v4528;

    // 0x141367383: xor r9, r8
    r9 = v4688;

    // 0x14136738a: mov rcx, r9
    rcx = v4699;

    // 0x141367391: mov r10, r9
    r10 = v4699;

    // 0x1413673e8: mov r9, r14
    r9 = v4528;

    // 0x1413673eb: xor r9, r8
    r9 = v4808;

    // 0x1413673f2: mov rcx, r9
    rcx = v4819;

    // 0x1413673f9: mov r10, r9
    r10 = v4819;

    // 0x141367425: mov r8, rsi
    r8 = v4885;

    // 0x141367432: mov rdi, rdx
    rdi = v4883;

    // 0x14136743c: mov rcx, rdi
    rcx = v4900;

    // 0x141367443: mov rax, rdi
    rax = v4900;

    // 0x141367450: mov r9, r8
    r9 = v4929;

    // 0x141367468: mov rdi, rdx
    rdi = v4883;

    // 0x141367472: mov rcx, rdi
    rcx = v4971;

    // 0x141367479: mov r8, rdi
    r8 = v4971;

    // 0x14136749a: mov rbx, rcx
    rbx = v5020;

    // 0x1413674ae: mov rdi, rdx
    rdi = v4883;

    // 0x1413674b8: mov rcx, rdi
    rcx = v5051;

    // 0x1413674bf: mov r8, rdi
    r8 = v5051;

    // 0x1413674f9: mov r10, qword ptr [rbp - 0x70]
    r10 = v2834;

    // 0x14136750e: sub rdi, r11
    rdi = v5157;

    // 0x141367511: imul rdi, rsi
    rdi = v5159;

    // 0x141367515: mov rcx, rbx
    rcx = v5027;

    // 0x14136752f: mov r8, rdx
    r8 = v4883;

    // 0x141367539: mov rcx, r8
    rcx = v5204;

    // 0x141367540: mov r9, r8
    r9 = v5204;

    // 0x14136757b: mov rbx, rsi
    rbx = v5286;

    // 0x141367596: mov rcx, rdx
    rcx = v5315;

    // 0x14136759d: mov r9, rdx
    r9 = v5315;

    // 0x1413675b8: add rdi, r11
    rdi = v5167;

    // 0x1413675bb: mov rax, r9
    rax = v5355;

    // 0x1413675d8: mov r11, qword ptr [rbp - 0x48]
    r11 = v4217;

    // 0x1413675dc: mov rsi, r11
    rsi = v5403;

    // 0x1413675e6: mov rcx, rsi
    rcx = v5414;

    // 0x1413675ed: mov rdx, rsi
    rdx = v5414;

    // 0x1413675fb: add r10, rdi
    r10 = v5373;

    // 0x14136760f: mov rdi, r11
    rdi = v5403;

    // 0x141367619: mov rcx, rdi
    rcx = v5477;

    // 0x141367620: mov rax, rdi
    rax = v5477;

    // 0x141367634: mov r13, r12
    r13 = v4325;

    // 0x14136764e: imul r14, rcx
    r14 = v5530;

    // 0x141367677: mov rsi, r11
    rsi = v5403;

    // 0x141367681: mov rcx, rsi
    rcx = v5597;

    // 0x141367688: mov rdi, rsi
    rdi = v5597;

    // 0x1413676be: mov rsi, r11
    rsi = v5403;

    // 0x1413676c8: mov rcx, rsi
    rcx = v5679;

    // 0x1413676cf: mov rdi, rsi
    rdi = v5679;

    // 0x141367702: mov rsi, r11
    rsi = v5403;

    // 0x14136770c: mov rcx, rsi
    rcx = v5752;

    // 0x141367713: mov rdi, rsi
    rdi = v5752;

    // 0x141367737: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4230;

    // 0x14136773e: mov rbx, r11
    rbx = v5817;

    // 0x141367741: xor rbx, rax
    rbx = t9;

    // 0x141367744: imul rbx, rax
    rbx = t10;

    // 0x141367748: mov rcx, rbx
    rcx = v5828;

    // 0x14136774b: shr rcx, 0x3c
    rcx = t11;

    // 0x14136774f: mov rdx, rbx
    rdx = v5828;

    // 0x141367752: shr rdx, 0x20
    rdx = t12;

    // 0x141367756: shr rdx, cl
    rdx = t13;

    // 0x141367766: xor rdx, rbx
    rdx = t14;

    // 0x141367769: imul rdx, rax
    rdx = t15;

    // 0x141367777: mov rdi, r11
    rdi = v5817;

    // 0x14136777a: xor rdi, rax
    rdi = t16;

    // 0x14136777d: imul rdi, rax
    rdi = t17;

    // 0x141367781: mov rcx, rdi
    rcx = v5889;

    // 0x141367784: shr rcx, 0x3c
    rcx = t18;

    // 0x141367788: mov rbx, rdi
    rbx = v5889;

    // 0x14136778b: shr rbx, 0x20
    rbx = t19;

    // 0x14136778f: shr rbx, cl
    rbx = t20;

    // 0x141367792: xor rbx, rdi
    rbx = t21;

    // 0x141367795: imul rbx, rax
    rbx = t22;

    // 0x141367799: xor rbx, rdx
    rbx = t23;

    // 0x1413677a6: xor rsi, rbx
    rsi = t24;

    // 0x1413677b3: mov r15, r11
    r15 = v5817;

    // 0x1413677b6: xor r15, rbx
    r15 = t25;

    // 0x1413677b9: imul r15, rbx
    r15 = t26;

    // 0x1413677bd: mov rcx, r15
    rcx = v5956;

    // 0x1413677c0: shr rcx, 0x3c
    rcx = t27;

    // 0x1413677c4: mov rdi, r15
    rdi = v5956;

    // 0x1413677c7: shr rdi, 0x20
    rdi = t28;

    // 0x1413677cb: shr rdi, cl
    rdi = t29;

    // 0x1413677ce: xor rdi, r15
    rdi = t30;

    // 0x1413677d1: imul rdi, rbx
    rdi = t31;

    // 0x1413677d5: xor rdi, rdx
    rdi = t32;

    // 0x1413677e2: mov rax, r11
    rax = v5817;

    // 0x1413677e5: xor rax, rbx
    rax = t33;

    // 0x1413677e8: imul rax, rbx
    rax = t34;

    // 0x1413677ec: mov rcx, rax
    rcx = v6014;

    // 0x1413677ef: shr rcx, 0x3c
    rcx = t35;

    // 0x1413677f3: mov r15, rax
    r15 = v6014;

    // 0x1413677f6: shr r15, 0x20
    r15 = t36;

    // 0x1413677fa: shr r15, cl
    r15 = t37;

    // 0x141367807: xor rcx, rdi
    rcx = t38;

    // 0x14136780a: or rcx, rsi
    rcx = t39;

    // 0x14136780d: xor r15, rax
    r15 = t40;

    // 0x141367810: imul r15, rbx
    r15 = t41;

    // 0x141367814: xor r15, rdx
    r15 = t42;

    // 0x141367821: xor rsi, r15
    rsi = t43;

    // 0x141367824: mov al, byte ptr [rbp - 1]
    rax = t44;

    // 0x141367827: and al, byte ptr [rbp - 2]
    rax = t44;

    // 0x14136782a: and al, r8b
    rax = t44;

    // 0x14136783b: mov r8, qword ptr [rbp - 0x38]
    r8 = v3017;

    // 0x141367845: lea rax, [r14 + r9]
    rax = v5551;

    // 0x141367860: imul r15, rdi
    r15 = v6149;

    // 0x141367867: or rsi, rcx
    rsi = t45;

    // 0x14136786a: sete r13b
    r13 = t46;

    // 0x141367878: mov rdi, r11
    rdi = v5817;

    // 0x14136787b: xor rdi, rsi
    rdi = t47;

    // 0x14136787e: imul rdi, rsi
    rdi = t48;

    // 0x141367882: mov rcx, rdi
    rcx = v6201;

    // 0x141367885: shr rcx, 0x3c
    rcx = t49;

    // 0x141367889: mov rbx, rdi
    rbx = v6201;

    // 0x14136788c: shr rbx, 0x20
    rbx = t50;

    // 0x141367890: shr rbx, cl
    rbx = t51;

    // 0x141367893: xor rbx, rdi
    rbx = t52;

    // 0x141367896: imul rbx, rsi
    rbx = t53;

    // 0x14136789a: xor rbx, rdx
    rbx = t54;

    // 0x1413678a4: mov rcx, rbx
    rcx = v6241;

    // 0x1413678a7: sub rcx, r10
    rcx = t55;

    // 0x1413678aa: sub rcx, r14
    rcx = t56;

    // 0x1413678ad: sub rcx, r9
    rcx = v6269;

    // 0x1413678b0: sub rcx, r15
    rcx = t57;

    // 0x1413678bd: add rdx, rcx
    rdx = t58;

    // 0x1413678d7: and r13d, r8d
    r13 = t59;

    // 0x1413678da: imul rdx, r13
    rdx = t60;

    // 0x1413678de: mov rdi, r13
    rdi = v6330;

    // 0x1413678e1: add rcx, rdx
    rcx = t61;

    // 0x1413678f6: mov cl, byte ptr [rbp - 7]
    rcx = t62;

    // 0x1413678fb: mov dl, byte ptr [rbp - 6]
    rdx = t63;

    // 0x1413678fe: or dl, r10b
    rdx = t64;

    // 0x141367901: and dl, al
    rdx = t64;

    // 0x141367903: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4204;

    // 0x14136790a: sub rsi, r11
    rsi = t65;

    // 0x14136791b: mov r15, qword ptr [rbp - 0x50]
    r15 = v5139;

    // 0x141367922: mov r13, qword ptr [rbp - 0x58]
    r13 = v4929;

    // 0x141367929: mov r14, qword ptr [rbp - 0xb8]
    r14 = v5286;

    // 0x141367938: or edx, edi
    rdx = t59;

    // 0x14136793a: mov r12, rdi
    r12 = v6341;

    // 0x141367941: imul rdx, rsi
    rdx = t66;

    // 0x141367945: add rdx, r11
    rdx = t67;

    // 0x141367956: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4217;

    // 0x141367967: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4883;

    // 0x14136796e: mov r9, r11
    r9 = v6515;

    // 0x141367978: mov rcx, r9
    rcx = v6526;

    // 0x14136797f: mov r8, r9
    r8 = v6526;

    // 0x1413679a7: mov r9, r11
    r9 = v6515;

    // 0x1413679b1: mov rcx, r9
    rcx = v6587;

    // 0x1413679b8: mov rsi, r9
    rsi = v6587;

    // 0x1413679cc: imul rax, r15
    rax = v6557;

    // 0x1413679d0: mov rdi, rbx
    rdi = v6503;

    // 0x1413679f7: mov r15, r14
    r15 = v6444;

    // 0x1413679fa: add rdi, r8
    rdi = v6640;

    // 0x1413679fd: add r8, rax
    r8 = v6634;

    // 0x141367a00: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6104;

    // 0x141367a04: or rcx, qword ptr [rbp - 0x78]
    rcx = v5538;

    // 0x141367a08: mov r11, qword ptr [rbp - 0x18]
    r11 = v6157;

    // 0x141367a0c: or r11, r12
    r11 = t68;

    // 0x141367a0f: or r11, rcx
    r11 = t69;

    // 0x141367a15: imul r8, r11
    r8 = t70;

    // 0x141367a19: add r8, rdi
    r8 = t71;

    // 0x141367a1c: mov rax, qword ptr [rbp - 0xc8]
    rax = v5262;

    // 0x141367a38: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x141367a3f: mov rax, qword ptr [rbp - 0x60]
    rax = v6343;

    // 0x141367a51: setne dl
    rdx = t72;

    // 0x141367a66: or dl, dil
    rdx = t72;

    // 0x141367a69: and dl, r10b
    rdx = t73;

    // 0x141367a6f: or rdx, r11
    rdx = v6715;

    // 0x141367a72: imul rax, rdx
    rax = t74;

    // 0x141367a76: add rax, qword ptr [rbp - 0xf8]
    rax = t75;

    // 0x141367a85: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3343;

    // 0x141367a89: mov rax, qword ptr [rbp - 0x30]
    rax = v3312;

    // 0x141367aa2: mov r14, qword ptr [rbp - 0x20]
    r14 = v2792;

    // 0x141367aa9: lea r8, [rdi + rax]
    r8 = v6867;

    // 0x141367abd: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5139;

    // 0x141367ac1: imul r9, rbx
    r9 = v6915;

    // 0x141367ac8: add r9, rdi
    r9 = v6925;

    // 0x141367ad8: mov r10, rax
    r10 = v6867;

    // 0x141367ae1: mov r13, r10
    r13 = v6956;

    // 0x141367af5: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3690;

    // 0x141367aff: sub rdi, r10
    rdi = v6990;

    // 0x141367b02: imul rdi, rcx
    rdi = v6998;

    // 0x141367b06: mov rax, qword ptr [rbp - 0x100]
    rax = v4133;

    // 0x141367b10: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6869;

    // 0x141367b17: add r8, r10
    r8 = v6929;

    // 0x141367b1a: sub rax, r10
    rax = v7012;

    // 0x141367b1d: sub rcx, r10
    rcx = v7022;

    // 0x141367b2e: add r8, rax
    r8 = v7054;

    // 0x141367b31: sub rcx, rax
    rcx = v7070;

    // 0x141367b34: imul rcx, qword ptr [rbp - 0x40]
    rcx = t76;

    // 0x141367b39: add rcx, r8
    rcx = t77;

    // 0x141367b4e: imul rcx, rdx
    rcx = t78;

    // 0x141367b5c: add rdx, rcx
    rdx = t79;

    // 0x141367b5f: imul rdx, qword ptr [rbp - 0x110]
    rdx = t80;

    // 0x141367b79: mov r9, r14
    r9 = v6894;

    // 0x141367b7f: mov r8, qword ptr [rbp - 0x118]
    r8 = v4269;

    // 0x141367b86: sub rcx, r8
    rcx = t81;

    // 0x141367b93: add rdx, rcx
    rdx = t82;

    // 0x141367b96: imul rdx, rbx
    rdx = v7175;

    // 0x141367b9a: add r8, rdx
    r8 = t83;

    // 0x141367baa: sub rcx, r8
    rcx = t84;

    // 0x141367bb7: add rdi, rcx
    rdi = t85;

    // 0x141367bbe: add r8, rdi
    r8 = v7187;

    // 0x141367bc1: add rdi, rdx
    rdi = v7183;

    // 0x141367bc4: neg rdi
    rdi = t86;

    // 0x141367bc7: imul rdi, r11
    rdi = t87;

    // 0x141367bcb: add rdi, r8
    rdi = t88;

    // 0x141367be3: mov r13, qword ptr [rbp - 0x120]
    r13 = v4295;

    // 0x141367bea: sub rax, r13
    rax = v7275;

    // 0x141367bf7: mov r14, qword ptr [rbp - 0x128]
    r14 = v4282;

    // 0x141367bfe: sbb rdi, r14
    rdi = v7292;

    // 0x141367c1e: mov r11, r9
    r11 = v7154;

    // 0x141367c25: mov rax, qword ptr [rbp - 0x70]
    rax = v2834;

    // 0x141367c2c: imul rdx, rax
    rdx = v7316;

    // 0x141367c30: imul rcx, rax
    rcx = v7306;

    // 0x141367c34: add r13, rcx
    r13 = v7348;

    // 0x141367c37: adc r14, rdx
    r14 = v7344;

    // 0x141367c79: add r13, rax
    r13 = v7352;

    // 0x141367c7c: adc r14, r9
    r14 = v7360;

    // 0x141367c7f: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3017;

    // 0x141367c86: mov r10, qword ptr [rbp - 0x28]
    r10 = v2923;

    // 0x141367c90: mov r8, rdi
    r8 = v7457;

    // 0x141367ca9: mov r8, qword ptr [rbp - 0x40]
    r8 = v6341;

    // 0x141367cad: or edi, r8d
    rdi = t89;

    // 0x141367cb0: add rax, rcx
    rax = v7348;

    // 0x141367cb3: adc r9, rdx
    r9 = v7344;

    // 0x141367cbb: sbb rcx, r9
    rcx = v7524;

    // 0x141367cc2: mul rdi
    rax = t90;
    rdx = t91;

    // 0x141367cc5: or rdx, rcx
    rdx = v7552;

    // 0x141367cc8: add rax, r13
    rax = t92;

    // 0x141367ccb: adc rdx, r14
    rdx = t93;

    // 0x141367cf5: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4764;

    // 0x141367cff: mov r9, rbx
    r9 = v6923;

    // 0x141367d02: imul rcx, rbx
    rcx = v7614;

    // 0x141367d09: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4191;

    // 0x141367d24: mov rax, qword ptr [rbp - 0xb0]
    rax = v6241;

    // 0x141367d2b: sub rax, rcx
    rax = t94;

    // 0x141367d32: sub rax, rsi
    rax = v7660;

    // 0x141367d35: mov rcx, rax
    rcx = v7672;

    // 0x141367d42: add rax, rcx
    rax = t95;

    // 0x141367d45: add rsi, rdx
    rsi = v7638;

    // 0x141367d55: imul rax, r8
    rax = t96;

    // 0x141367d59: mov rbx, r8
    rbx = v7498;

    // 0x141367d5c: add rcx, rax
    rcx = t97;

    // 0x141367d67: mov r11, qword ptr [rbp - 0x138]
    r11 = v4243;

    // 0x141367d6e: mov rcx, rdi
    rcx = v7636;

    // 0x141367d9a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4929;

    // 0x141367dba: add rcx, rdx
    rcx = v7790;

    // 0x141367dbd: imul rcx, r9
    rcx = v7792;

    // 0x141367dd5: sub rdx, rsi
    rdx = v7804;

    // 0x141367de5: imul rdi, qword ptr [rbp - 0x78]
    rdi = v7836;

    // 0x141367dff: sub rdx, r8
    rdx = v7848;

    // 0x141367e0f: imul r9, qword ptr [rbp - 0x18]
    r9 = v7880;

    // 0x141367e24: imul r10, rbx
    r10 = t98;

    // 0x141367e28: add rax, r11
    rax = v7735;

    // 0x141367e2e: add rax, rsi
    rax = v7922;

    // 0x141367e34: add rax, r8
    rax = v7938;

    // 0x141367e3a: add rax, r10
    rax = t99;

    // 0x141367e47: add rcx, rax
    rcx = t100;

    // 0x141367e4a: add rcx, qword ptr [rbp - 0x60]
    rcx = t101;

    // 0x141367e55: pop rbp
    rbp = v2057;

    // 0x1403ae6e4: mov rsp, r12
    rsp = v6767;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6486;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6734;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    rax = v7102;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7137;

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
    rbx = v7254;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t102;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ae6f4: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t103;
    *(uint8_t*)0x7fff001fee4e = t104;
    *(uint8_t*)0x7fff001fee4d = t105;
    *(uint8_t*)0x7fff001fee4c = t106;
    *(uint8_t*)0x7fff001fee4b = t107;
    *(uint8_t*)0x7fff001fee4a = t108;
    *(uint8_t*)0x7fff001fee49 = t109;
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
    *(uint8_t*)0x7fff001fee77 = t110;
    *(uint8_t*)0x7fff001fee76 = t111;
    *(uint8_t*)0x7fff001fee75 = t112;
    *(uint8_t*)0x7fff001fee74 = t113;
    *(uint8_t*)0x7fff001fee73 = t114;
    *(uint8_t*)0x7fff001fee72 = t115;
    *(uint8_t*)0x7fff001fee71 = t116;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t117;
    *(uint8_t*)0x7fff001fee96 = t118;
    *(uint8_t*)0x7fff001fee95 = t119;
    *(uint8_t*)0x7fff001fee94 = t120;
    *(uint8_t*)0x7fff001fee93 = t121;
    *(uint8_t*)0x7fff001fee92 = t122;
    *(uint8_t*)0x7fff001fee91 = t123;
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
    *(uint8_t*)0x7fff001feecf = t124;
    *(uint8_t*)0x7fff001feece = t125;
    *(uint8_t*)0x7fff001feecd = t126;
    *(uint8_t*)0x7fff001feecc = t127;
    *(uint8_t*)0x7fff001feecb = t128;
    *(uint8_t*)0x7fff001feeca = t129;
    *(uint8_t*)0x7fff001feec9 = t130;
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
    *(uint8_t*)0x7fff001fee27 = t131;
    *(uint8_t*)0x7fff001fee26 = t132;
    *(uint8_t*)0x7fff001fee25 = t133;
    *(uint8_t*)0x7fff001fee24 = t134;
    *(uint8_t*)0x7fff001fee23 = t135;
    *(uint8_t*)0x7fff001fee22 = t136;
    *(uint8_t*)0x7fff001fee21 = t137;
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
    *(uint8_t*)0x7fff001fef2f = t138;
    *(uint8_t*)0x7fff001fef2e = t139;
    *(uint8_t*)0x7fff001fef2d = t140;
    *(uint8_t*)0x7fff001fef2c = t141;
    *(uint8_t*)0x7fff001fef2b = t142;
    *(uint8_t*)0x7fff001fef2a = t143;
    *(uint8_t*)0x7fff001fef29 = t144;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t145;
    *(uint8_t*)0x7fff001fef3e = t146;
    *(uint8_t*)0x7fff001fef3d = t147;
    *(uint8_t*)0x7fff001fef3c = t148;
    *(uint8_t*)0x7fff001fef3b = t149;
    *(uint8_t*)0x7fff001fef3a = t150;
    *(uint8_t*)0x7fff001fef39 = t151;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t152;
    *(uint8_t*)0x7fff001fef46 = t153;
    *(uint8_t*)0x7fff001fef45 = t154;
    *(uint8_t*)0x7fff001fef44 = t155;
    *(uint8_t*)0x7fff001fef43 = t156;
    *(uint8_t*)0x7fff001fef42 = t157;
    *(uint8_t*)0x7fff001fef41 = t158;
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
    *(uint8_t*)0x7fff001fef67 = t159;
    *(uint8_t*)0x7fff001fef66 = t160;
    *(uint8_t*)0x7fff001fef65 = t161;
    *(uint8_t*)0x7fff001fef64 = t162;
    *(uint8_t*)0x7fff001fef63 = t163;
    *(uint8_t*)0x7fff001fef62 = t164;
    *(uint8_t*)0x7fff001fef61 = t165;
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
    *(uint8_t*)0x7fff001fef97 = t166;
    *(uint8_t*)0x7fff001fef96 = t167;
    *(uint8_t*)0x7fff001fef95 = t168;
    *(uint8_t*)0x7fff001fef94 = t169;
    *(uint8_t*)0x7fff001fef93 = t170;
    *(uint8_t*)0x7fff001fef92 = t171;
    *(uint8_t*)0x7fff001fef91 = t172;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t173;
    *(uint8_t*)0x7fff001fef9e = t174;
    *(uint8_t*)0x7fff001fef9d = t175;
    *(uint8_t*)0x7fff001fef9c = t176;
    *(uint8_t*)0x7fff001fef9b = t177;
    *(uint8_t*)0x7fff001fef9a = t178;
    *(uint8_t*)0x7fff001fef99 = t179;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t180;
    *(uint8_t*)0x7fff001fefb6 = t181;
    *(uint8_t*)0x7fff001fefb5 = t182;
    *(uint8_t*)0x7fff001fefb4 = t183;
    *(uint8_t*)0x7fff001fefb3 = t184;
    *(uint8_t*)0x7fff001fefb2 = t185;
    *(uint8_t*)0x7fff001fefb1 = t186;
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

    // 0x14041b507: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fc8626: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fc8637: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141366d80: push rbp
    *(uint8_t*)0x7fff001fee37 = t159;
    *(uint8_t*)0x7fff001fee36 = t160;
    *(uint8_t*)0x7fff001fee35 = t161;
    *(uint8_t*)0x7fff001fee34 = t162;
    *(uint8_t*)0x7fff001fee33 = t163;
    *(uint8_t*)0x7fff001fee32 = t164;
    *(uint8_t*)0x7fff001fee31 = t165;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141366daa: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xaf57c3586bca031b;

    // 0x141366dad: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141366dbd: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xaf57c3586bca031c;

    // 0x141366dc4: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2834;

    // 0x141366dda: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v2847;

    // 0x141366dfc: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x6c13e5feb3344dcf;

    // 0x141366dff: setb byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x141366e0f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x6c13e5feb3344dd0;

    // 0x141366e15: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v2923;

    // 0x141366e47: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x51ced7402b60bb4b;

    // 0x141366e4a: setb byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x141366e5a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x51ced7402b60bb4c;

    // 0x141366e5d: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0xee;
    *(uint8_t*)0x7fff001fee16 = 0x69;
    *(uint8_t*)0x7fff001fee15 = 0xd3;
    *(uint8_t*)0x7fff001fee14 = 0x71;
    *(uint8_t*)0x7fff001fee13 = 0xec;
    *(uint8_t*)0x7fff001fee12 = 0xf3;
    *(uint8_t*)0x7fff001fee11 = 0xdb;
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x141366e67: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3017;

    // 0x141366f2d: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141366f35: cmp rdi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x141366f4a: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0xfe;
    *(uint8_t*)0x7fff001fee06 = 0x35;
    *(uint8_t*)0x7fff001fee05 = 0x73;
    *(uint8_t*)0x7fff001fee04 = 0x3f;
    *(uint8_t*)0x7fff001fee03 = 0x51;
    *(uint8_t*)0x7fff001fee02 = 0xdf;
    *(uint8_t*)0x7fff001fee01 = 0x71;
    *(uint64_t*)0x7fff001fee00 = v3312;

    // 0x141366f74: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x141366fce: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14136700f: cmp r8, rsi
    *(bytes<0>*)<sym> = v3396;

    // 0x141367016: cmp rdx, rsi
    *(bytes<0>*)<sym> = v3427;

    // 0x141367032: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14136704d: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0x53;
    *(uint8_t*)0x7fff001fed06 = 0x24;
    *(uint8_t*)0x7fff001fed05 = 0x95;
    *(uint8_t*)0x7fff001fed04 = 0x91;
    *(uint8_t*)0x7fff001fed03 = 0x44;
    *(uint8_t*)0x7fff001fed02 = 0x48;
    *(uint8_t*)0x7fff001fed01 = 0x31;
    *(uint64_t*)0x7fff001fed00 = v3690;

    // 0x141367057: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3343;

    // 0x1413670f8: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413670ff: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x627a36c;

    // 0x14136713a: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14136714a: test r12d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14136715e: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x3411a12;

    // 0x141367181: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x51;
    *(uint8_t*)0x7fff001fed36 = 0x5a;
    *(uint8_t*)0x7fff001fed35 = 0x8;
    *(uint8_t*)0x7fff001fed34 = 0xd0;
    *(uint8_t*)0x7fff001fed33 = 0x96;
    *(uint8_t*)0x7fff001fed32 = 0x27;
    *(uint8_t*)0x7fff001fed31 = 0xa3;
    *(uint64_t*)0x7fff001fed30 = v4133;

    // 0x1413671a7: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xa8;
    *(uint8_t*)0x7fff001feda6 = 0x1a;
    *(uint8_t*)0x7fff001feda5 = 0x4e;
    *(uint8_t*)0x7fff001feda4 = 0x67;
    *(uint8_t*)0x7fff001feda3 = 0x4f;
    *(uint8_t*)0x7fff001feda2 = 0x73;
    *(uint8_t*)0x7fff001feda1 = 0x11;
    *(uint64_t*)0x7fff001feda0 = v4191;

    // 0x1413671b2: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t187;
    *(uint8_t*)0x7fff001fed4e = t188;
    *(uint8_t*)0x7fff001fed4d = t189;
    *(uint8_t*)0x7fff001fed4c = t190;
    *(uint8_t*)0x7fff001fed4b = t191;
    *(uint8_t*)0x7fff001fed4a = t192;
    *(uint8_t*)0x7fff001fed49 = t193;
    *(uint64_t*)0x7fff001fed48 = v4204;

    // 0x1413671bd: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x60;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v4217;

    // 0x1413671c8: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t194;
    *(uint8_t*)0x7fff001fed66 = t195;
    *(uint8_t*)0x7fff001fed65 = t196;
    *(uint8_t*)0x7fff001fed64 = t197;
    *(uint8_t*)0x7fff001fed63 = t198;
    *(uint8_t*)0x7fff001fed62 = t199;
    *(uint8_t*)0x7fff001fed61 = t200;
    *(uint64_t*)0x7fff001fed60 = v4230;

    // 0x1413671d6: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v4243;

    // 0x1413671e4: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t201;
    *(uint8_t*)0x7fff001fed26 = t202;
    *(uint8_t*)0x7fff001fed25 = t203;
    *(uint8_t*)0x7fff001fed24 = t204;
    *(uint8_t*)0x7fff001fed23 = t205;
    *(uint8_t*)0x7fff001fed22 = t206;
    *(uint8_t*)0x7fff001fed21 = t207;
    *(uint64_t*)0x7fff001fed20 = v4256;

    // 0x1413671f2: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t208;
    *(uint8_t*)0x7fff001fed1e = t209;
    *(uint8_t*)0x7fff001fed1d = t210;
    *(uint8_t*)0x7fff001fed1c = t211;
    *(uint8_t*)0x7fff001fed1b = t212;
    *(uint8_t*)0x7fff001fed1a = t213;
    *(uint8_t*)0x7fff001fed19 = t214;
    *(uint64_t*)0x7fff001fed18 = v4269;

    // 0x141367200: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4282;

    // 0x14136720e: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4295;

    // 0x141367226: mov qword ptr [rdx + r11], rcx
    *(uint8_t*)0x7fff001ff00f = 0x51;
    *(uint8_t*)0x7fff001ff00e = 0x5a;
    *(uint8_t*)0x7fff001ff00d = 0x8;
    *(uint8_t*)0x7fff001ff00c = 0xd0;
    *(uint8_t*)0x7fff001ff00b = 0x96;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xa3;
    *(uint64_t*)0x7fff001ff008 = v4181;

    // 0x141367278: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0xbc;
    *(uint8_t*)0x7fff001fed3e = 0x16;
    *(uint8_t*)0x7fff001fed3d = 0xca;
    *(uint8_t*)0x7fff001fed3c = 0x60;
    *(uint8_t*)0x7fff001fed3b = 0xa3;
    *(uint8_t*)0x7fff001fed3a = 0xbb;
    *(uint8_t*)0x7fff001fed39 = 0x30;
    *(uint64_t*)0x7fff001fed38 = v4380;

    // 0x1413672ae: mov dword ptr [r8 + rdx], edi
    *(uint8_t*)0x7fff001fed9b = 0xe;
    *(uint8_t*)0x7fff001fed9a = 0xc1;
    *(uint8_t*)0x7fff001fed99 = 0x82;
    *(uint8_t*)0x7fff001fed98 = 0x26;
    *(uint32_t*)0x7fff001fed98 = 0xec18226;

    // 0x1413672d0: cmp r8, rdi
    *(bytes<0>*)<sym> = t215;

    // 0x1413672d3: adc eax, 0
    *(bytes<0>*)<sym> = t216;

    // 0x1413673c2: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0xd9;
    *(uint8_t*)0x7fff001fed2e = 0x25;
    *(uint8_t*)0x7fff001fed2d = 0xa6;
    *(uint8_t*)0x7fff001fed2c = 0xb5;
    *(uint8_t*)0x7fff001fed2b = 0x71;
    *(uint8_t*)0x7fff001fed2a = 0x58;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v4764;

    // 0x141367419: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3afe73c6d20ef472;

    // 0x141367453: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4929;

    // 0x14136749d: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x12;
    *(uint8_t*)0x7fff001fed56 = 0x61;
    *(uint8_t*)0x7fff001fed55 = 0x9d;
    *(uint8_t*)0x7fff001fed54 = 0xd;
    *(uint8_t*)0x7fff001fed53 = 0x2d;
    *(uint8_t*)0x7fff001fed52 = 0x84;
    *(uint8_t*)0x7fff001fed51 = 0x15;
    *(uint64_t*)0x7fff001fed50 = v5020;

    // 0x1413674e0: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x1d;
    *(uint8_t*)0x7fff001fed5e = 0x77;
    *(uint8_t*)0x7fff001fed5d = 0xc5;
    *(uint8_t*)0x7fff001fed5c = 0x9c;
    *(uint8_t*)0x7fff001fed5b = 0x31;
    *(uint8_t*)0x7fff001fed5a = 0x2f;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v5100;

    // 0x1413674f2: mov byte ptr [rbp - 5], sil
    *(uint8_t*)0x7fff001fee2b = 0x42;

    // 0x141367500: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5139;

    // 0x141367528: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0xe;
    *(uint8_t*)0x7fff001fed72 = 0xc1;
    *(uint8_t*)0x7fff001fed71 = 0x82;
    *(uint64_t*)0x7fff001fed70 = v4883;

    // 0x141367566: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x56;
    *(uint8_t*)0x7fff001fed6e = 0x79;
    *(uint8_t*)0x7fff001fed6d = 0x1d;
    *(uint8_t*)0x7fff001fed6c = 0x2c;
    *(uint8_t*)0x7fff001fed6b = 0x73;
    *(uint8_t*)0x7fff001fed6a = 0xbc;
    *(uint8_t*)0x7fff001fed69 = 0x84;
    *(uint64_t*)0x7fff001fed68 = v5262;

    // 0x14136757e: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5286;

    // 0x1413675b1: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0xe5;
    *(uint8_t*)0x7fff001fed46 = 0xf3;
    *(uint8_t*)0x7fff001fed45 = 0x87;
    *(uint8_t*)0x7fff001fed44 = 0x26;
    *(uint8_t*)0x7fff001fed43 = 0xd9;
    *(uint8_t*)0x7fff001fed42 = 0xb;
    *(uint8_t*)0x7fff001fed41 = 0x46;
    *(uint64_t*)0x7fff001fed40 = v5355;

    // 0x14136764a: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5538;

    // 0x141367662: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xf5;
    *(uint8_t*)0x7fff001fed8e = 0xc8;
    *(uint8_t*)0x7fff001fed8d = 0x4;
    *(uint8_t*)0x7fff001fed8c = 0x4b;
    *(uint8_t*)0x7fff001fed8b = 0xdc;
    *(uint8_t*)0x7fff001fed8a = 0xe3;
    *(uint8_t*)0x7fff001fed89 = 0xa2;
    *(uint64_t*)0x7fff001fed88 = v5564;

    // 0x141367669: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1413676a9: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x6d;
    *(uint8_t*)0x7fff001fed96 = 0x52;
    *(uint8_t*)0x7fff001fed95 = 0x97;
    *(uint8_t*)0x7fff001fed94 = 0x22;
    *(uint8_t*)0x7fff001fed93 = 0xd3;
    *(uint8_t*)0x7fff001fed92 = 0xc7;
    *(uint8_t*)0x7fff001fed91 = 0xc3;
    *(uint64_t*)0x7fff001fed90 = v5646;

    // 0x1413676b0: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1413676f4: mov byte ptr [rbp - 4], r8b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x141367833: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6104;

    // 0x14136785c: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6157;

    // 0x14136789d: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t217;
    *(uint8_t*)0x7fff001fed86 = t218;
    *(uint8_t*)0x7fff001fed85 = t219;
    *(uint8_t*)0x7fff001fed84 = t220;
    *(uint8_t*)0x7fff001fed83 = t221;
    *(uint8_t*)0x7fff001fed82 = t222;
    *(uint8_t*)0x7fff001fed81 = t223;
    *(uint64_t*)0x7fff001fed80 = v6241;

    // 0x1413678d7: and r13d, r8d
    *(bytes<0>*)<sym> = t224;

    // 0x1413678e4: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t225;
    *(uint8_t*)0x7fff001fedd6 = t226;
    *(uint8_t*)0x7fff001fedd5 = t227;
    *(uint8_t*)0x7fff001fedd4 = t228;
    *(uint8_t*)0x7fff001fedd3 = t229;
    *(uint8_t*)0x7fff001fedd2 = t230;
    *(uint8_t*)0x7fff001fedd1 = t231;
    *(uint64_t*)0x7fff001fedd0 = v6343;

    // 0x14136793d: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t232;
    *(uint8_t*)0x7fff001fedf6 = t233;
    *(uint8_t*)0x7fff001fedf5 = t234;
    *(uint8_t*)0x7fff001fedf4 = t235;
    *(uint8_t*)0x7fff001fedf3 = t236;
    *(uint8_t*)0x7fff001fedf2 = t237;
    *(uint8_t*)0x7fff001fedf1 = t238;
    *(uint64_t*)0x7fff001fedf0 = v6341;

    // 0x141367a43: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t239;
    *(uint8_t*)0x7fff001fee46 = t240;
    *(uint8_t*)0x7fff001fee45 = t241;
    *(uint8_t*)0x7fff001fee44 = t242;
    *(uint8_t*)0x7fff001fee43 = t243;
    *(uint8_t*)0x7fff001fee42 = t244;
    *(uint8_t*)0x7fff001fee41 = t245;
    *(uint64_t*)0x7fff001fee40 = v6769;

    // 0x141367a47: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t246;
    *(uint8_t*)0x7fff001fee4e = t247;
    *(uint8_t*)0x7fff001fee4d = t248;
    *(uint8_t*)0x7fff001fee4c = t249;
    *(uint8_t*)0x7fff001fee4b = t250;
    *(uint8_t*)0x7fff001fee4a = t251;
    *(uint8_t*)0x7fff001fee49 = t252;
    *(uint64_t*)0x7fff001fee48 = v6486;

    // 0x141367a4c: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t253;
    *(uint8_t*)0x7fff001fee8e = t254;
    *(uint8_t*)0x7fff001fee8d = t255;
    *(uint8_t*)0x7fff001fee8c = t256;
    *(uint8_t*)0x7fff001fee8b = t257;
    *(uint8_t*)0x7fff001fee8a = t258;
    *(uint8_t*)0x7fff001fee89 = t259;
    *(uint64_t*)0x7fff001fee88 = v6734;

    // 0x141367a7d: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t260;
    *(uint8_t*)0x7fff001feeee = t261;
    *(uint8_t*)0x7fff001feeed = t262;
    *(uint8_t*)0x7fff001feeec = t263;
    *(uint8_t*)0x7fff001feeeb = t264;
    *(uint8_t*)0x7fff001feeea = t265;
    *(uint8_t*)0x7fff001feee9 = t266;
    *(uint64_t*)0x7fff001feee8 = v6846;

    // 0x141367a90: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x1;
    *(uint8_t*)0x7fff001fee26 = 0xca;
    *(uint8_t*)0x7fff001fee25 = 0x8c;
    *(uint8_t*)0x7fff001fee24 = 0xc0;
    *(uint8_t*)0x7fff001fee23 = 0xae;
    *(uint8_t*)0x7fff001fee22 = 0x20;
    *(uint8_t*)0x7fff001fee21 = 0x8e;
    *(uint64_t*)0x7fff001fee20 = v6869;

    // 0x141367b3c: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t267;
    *(uint8_t*)0x7fff001fef36 = t268;
    *(uint8_t*)0x7fff001fef35 = t269;
    *(uint8_t*)0x7fff001fef34 = t270;
    *(uint8_t*)0x7fff001fef33 = t271;
    *(uint8_t*)0x7fff001fef32 = t272;
    *(uint8_t*)0x7fff001fef31 = t273;
    *(uint64_t*)0x7fff001fef30 = v7102;

    // 0x141367b67: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t274;
    *(uint8_t*)0x7fff001fef46 = t275;
    *(uint8_t*)0x7fff001fef45 = t276;
    *(uint8_t*)0x7fff001fef44 = t277;
    *(uint8_t*)0x7fff001fef43 = t278;
    *(uint8_t*)0x7fff001fef42 = t279;
    *(uint8_t*)0x7fff001fef41 = t280;
    *(uint64_t*)0x7fff001fef40 = v7137;

    // 0x141367bce: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t281;
    *(uint8_t*)0x7fff001fef96 = t282;
    *(uint8_t*)0x7fff001fef95 = t283;
    *(uint8_t*)0x7fff001fef94 = t284;
    *(uint8_t*)0x7fff001fef93 = t285;
    *(uint8_t*)0x7fff001fef92 = t286;
    *(uint8_t*)0x7fff001fef91 = t287;
    *(uint64_t*)0x7fff001fef90 = v7254;

    // 0x141367cad: or edi, r8d
    *(bytes<0>*)<sym> = t288;

    // 0x141367cce: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t289;
    *(uint8_t*)0x7fff001fefa6 = t290;
    *(uint8_t*)0x7fff001fefa5 = t291;
    *(uint8_t*)0x7fff001fefa4 = t292;
    *(uint8_t*)0x7fff001fefa3 = t293;
    *(uint8_t*)0x7fff001fefa2 = t294;
    *(uint8_t*)0x7fff001fefa1 = t295;
    *(uint64_t*)0x7fff001fefa0 = v7563;

    // 0x141367cd6: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t296;
    *(uint8_t*)0x7fff001fefae = t297;
    *(uint8_t*)0x7fff001fefad = t298;
    *(uint8_t*)0x7fff001fefac = t299;
    *(uint8_t*)0x7fff001fefab = t300;
    *(uint8_t*)0x7fff001fefaa = t301;
    *(uint8_t*)0x7fff001fefa9 = t302;
    *(uint64_t*)0x7fff001fefa8 = v7571;

    // 0x141367d5f: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t303;
    *(uint8_t*)0x7fff001fefde = t304;
    *(uint8_t*)0x7fff001fefdd = t305;
    *(uint8_t*)0x7fff001fefdc = t306;
    *(uint8_t*)0x7fff001fefdb = t307;
    *(uint8_t*)0x7fff001fefda = t308;
    *(uint8_t*)0x7fff001fefd9 = t309;
    *(uint64_t*)0x7fff001fefd8 = v7716;

    // 0x141367d88: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xd2;
    *(uint8_t*)0x7fff001fefe6 = 0xc2;
    *(uint8_t*)0x7fff001fefe5 = 0x30;
    *(uint8_t*)0x7fff001fefe4 = 0x3f;
    *(uint8_t*)0x7fff001fefe3 = 0x4;
    *(uint8_t*)0x7fff001fefe2 = 0xe1;
    *(uint8_t*)0x7fff001fefe1 = 0x1a;
    *(uint64_t*)0x7fff001fefe0 = v7757;

    // 0x1403ae6e7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xe6;
    *(uint64_t*)0x7fff001fee38 = 0x1403ae6ec;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t310;

    // 0x1403ae6f4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xe6;
    *(uint64_t*)0x7fff001feff8 = 0x1403ae6f8;

    // 0x515a08d09627a36c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t311;
    *(uint8_t*)0x515a08d09627a36c = t311;

    // 0x515a08d09627a36e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t312;
    *(uint8_t*)0x515a08d09627a36c = t312;

    // 0x515a08d09627a370: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t313;
    *(uint8_t*)0x515a08d09627a36c = t313;

    // 0x515a08d09627a372: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t314;
    *(uint8_t*)0x515a08d09627a36c = t314;

    // 0x515a08d09627a374: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t315;
    *(uint8_t*)0x515a08d09627a36c = t315;

    // 0x515a08d09627a376: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t316;
    *(uint8_t*)0x515a08d09627a36c = t316;

    // 0x515a08d09627a378: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t317;
    *(uint8_t*)0x515a08d09627a36c = t317;

    // 0x515a08d09627a37a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t318;
    *(uint8_t*)0x515a08d09627a36c = t318;

    // 0x515a08d09627a37c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t319;
    *(uint8_t*)0x515a08d09627a36c = t319;

    // 0x515a08d09627a37e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t320;
    *(uint8_t*)0x515a08d09627a36c = t320;

    // 0x515a08d09627a380: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t321;
    *(uint8_t*)0x515a08d09627a36c = t321;

    // 0x515a08d09627a382: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t322;
    *(uint8_t*)0x515a08d09627a36c = t322;

    // 0x515a08d09627a384: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t323;
    *(uint8_t*)0x515a08d09627a36c = t323;

    // 0x515a08d09627a386: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t324;
    *(uint8_t*)0x515a08d09627a36c = t324;

    // 0x515a08d09627a388: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t325;
    *(uint8_t*)0x515a08d09627a36c = t325;

    // 0x515a08d09627a38a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t326;
    *(uint8_t*)0x515a08d09627a36c = t326;

    // 0x515a08d09627a38c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t327;
    *(uint8_t*)0x515a08d09627a36c = t327;

    // 0x515a08d09627a38e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t328;
    *(uint8_t*)0x515a08d09627a36c = t328;

    // 0x515a08d09627a390: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t329;
    *(uint8_t*)0x515a08d09627a36c = t329;

    // 0x515a08d09627a392: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t330;
    *(uint8_t*)0x515a08d09627a36c = t330;

    // 0x515a08d09627a394: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t331;
    *(uint8_t*)0x515a08d09627a36c = t331;

    // 0x515a08d09627a396: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t332;
    *(uint8_t*)0x515a08d09627a36c = t332;

    // 0x515a08d09627a398: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t333;
    *(uint8_t*)0x515a08d09627a36c = t333;

    // 0x515a08d09627a39a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t334;
    *(uint8_t*)0x515a08d09627a36c = t334;

    // 0x515a08d09627a39c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t335;
    *(uint8_t*)0x515a08d09627a36c = t335;

    // 0x515a08d09627a39e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t336;
    *(uint8_t*)0x515a08d09627a36c = t336;

    // 0x515a08d09627a3a0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t337;
    *(uint8_t*)0x515a08d09627a36c = t337;

    // 0x515a08d09627a3a2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t338;
    *(uint8_t*)0x515a08d09627a36c = t338;

    // 0x515a08d09627a3a4: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t339;
    *(uint8_t*)0x515a08d09627a36c = t339;

    // 0x515a08d09627a3a6: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t340;
    *(uint8_t*)0x515a08d09627a36c = t340;

    // 0x515a08d09627a3a8: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t341;
    *(uint8_t*)0x515a08d09627a36c = t341;

    // 0x515a08d09627a3aa: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t342;
    *(uint8_t*)0x515a08d09627a36c = t342;

    // 0x515a08d09627a3ac: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t343;
    *(uint8_t*)0x515a08d09627a36c = t343;

    // 0x515a08d09627a3ae: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t344;
    *(uint8_t*)0x515a08d09627a36c = t344;

    // 0x515a08d09627a3b0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t345;
    *(uint8_t*)0x515a08d09627a36c = t345;

    // 0x515a08d09627a3b2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t346;
    *(uint8_t*)0x515a08d09627a36c = t346;

    // 0x515a08d09627a3b4: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t347;
    *(uint8_t*)0x515a08d09627a36c = t347;

    // 0x515a08d09627a3b6: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t348;
    *(uint8_t*)0x515a08d09627a36c = t348;

    // 0x515a08d09627a3b8: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t349;
    *(uint8_t*)0x515a08d09627a36c = t349;

    // 0x515a08d09627a3ba: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t350;
    *(uint8_t*)0x515a08d09627a36c = t350;

    // 0x515a08d09627a3bc: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t351;
    *(uint8_t*)0x515a08d09627a36c = t351;

    // 0x515a08d09627a3be: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t352;
    *(uint8_t*)0x515a08d09627a36c = t352;

    // 0x515a08d09627a3c0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t353;
    *(uint8_t*)0x515a08d09627a36c = t353;
```
