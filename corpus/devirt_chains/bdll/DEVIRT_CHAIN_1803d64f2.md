# Devirtualized pseudocode — chain bdll_1803d64f2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d64f2` |
| seed | `0x69552dfc31b952c8` |
| insns_emulated | `4000` |
| expected_insns | `1583` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd4dc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1520 |
| raw mem_writes | 6182 |
| stmts after lifting | 3172 |
| constant-only writes before fold | 2115 |
| constant-only writes after fold  | 2115 |
| byte-stores coalesced | 161 |
| stmts killed by DCE | 1314 |
| CSE duplicate RHS avoided | 48 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd4de
```

## CSE common sub-expressions

```
    t1 = (v4005 - v3996)
    t2 = (v4018 + v4026)
    t3 = (v6146 + v4213)
    t4 = (v6153 + v6122)
    t5 = (v6177 + v6169)
    t6 = zext<?>(v6649)
    t7 = zext<?>(v6652)
    t8 = zext<?>(v6660)
    t9 = zext<?>(v6663)
   t10 = (v6671 >> 0x1b)
   t11 = zext<?>(v6680)
   t12 = zext<?>(v6683)
   t13 = zext<?>(v6699)
   t14 = zext<?>(v6708)
   t15 = (v6700 << 0x1b)
   t16 = (v6664 | v6716)
   t17 = (v6730 >> 0x36)
   t18 = concat(extract<63:16>(v6732), (extract<15:0>(v6732) + zext<?>(v6741)))
   t19 = (v6776 & v6723)
   t20 = (v6778 + v6609)
   t21 = zext<?>(v6794)
   t22 = (v6795 << 0x36)
   t23 = (v6785 + v6797)
   t24 = (v6804 - v6567)
   t25 = (v7181 ^ v7177)
   t26 = (v7183 * v7177)
   t27 = (v7194 >> 0x3c)
   t28 = (v7203 >> 0x20)
   t29 = zext<?>(v7214)
   t30 = (v7207 >> (zext<64>(extract<7:0>(v7196)) & 0x3f))
   t31 = (v7217 ^ v7190)
   t32 = (v7224 * v7177)
   t33 = (v7237 ^ v7235)
   t34 = (v7239 * v7235)
   t35 = (v7250 >> 0x3c)
   t36 = (v7259 >> 0x20)
   t37 = zext<?>(v7270)
   t38 = (v7263 >> (zext<64>(extract<7:0>(v7252)) & 0x3f))
   t39 = (v7273 ^ v7246)
   t40 = (v7280 * v7235)
   t41 = (v7287 ^ v7231)
   t42 = (v7298 ^ v7291)
   t43 = (v7309 ^ v7307)
   t44 = (v7311 * v7307)
   t45 = (v7322 >> 0x3c)
   t46 = (v7331 >> 0x20)
   t47 = zext<?>(v7342)
   t48 = (v7335 >> (zext<64>(extract<7:0>(v7324)) & 0x3f))
   t49 = (v7345 ^ v7318)
   t50 = (v7352 * v7307)
   t51 = (v7359 ^ v7231)
   t52 = (v7370 ^ v7363)
   t53 = (v7381 ^ v7379)
   t54 = (v7383 * v7379)
   t55 = (v7394 >> 0x3c)
   t56 = (v7403 >> 0x20)
   t57 = zext<?>(v7414)
   t58 = (v7407 >> (zext<64>(extract<7:0>(v7396)) & 0x3f))
   t59 = (v7372 | v7300)
   t60 = (v7417 ^ v7390)
   t61 = (v7431 * v7379)
   t62 = (v7438 ^ v7231)
   t63 = (v7449 ^ v7442)
   t64 = (v7451 | v7424)
   t65 = concat(0x0, ((v7470 == 0) ? 0x1 : 0x0))
   t66 = zext<?>(v7524)
   t67 = (v9215 - v9213)
   t68 = (v9217 + v9206)
   t69 = (v9233 - v9213)
   t70 = (v9261 + v9259)
   t71 = (v9443 - v9435)
   t72 = (v9445 + v9453)
   t73 = (v9469 - v9435)
   t74 = (v9479 + v9453)
   t75 = (v10964 * v10962)
   t76 = (v10970 >> 0x20)
   t77 = (v10979 >> 0x3c)
   t78 = (v10972 >> (zext<64>(extract<7:0>(v10981)) & 0x3f))
   t79 = (v10988 ^ v10966)
   t80 = (v10995 * v10962)
   t81 = (v11002 ^ v10960)
   t82 = (v11013 * v11006)
   t83 = -(v11015)
   t84 = (v11031 * v11006)
   t85 = -(v11033)
   t86 = (v11049 * v11006)
   t87 = -(v11051)
   t88 = (v11067 * v11006)
   t89 = -(v11069)
   t90 = (v11085 * v11006)
   t91 = (v11091 ^ v10960)
   t92 = (v11093 ^ v11087)
   t93 = (v11107 * v11006)
   t94 = (v11113 - v11109)
   t95 = extract<63:56>(v2059)
   t96 = extract<55:48>(v2059)
   t97 = extract<47:40>(v2059)
   t98 = extract<39:32>(v2059)
   t99 = extract<31:24>(v2059)
  t100 = extract<23:16>(v2059)
  t101 = extract<15:8>(v2059)
  t102 = extract<63:56>(v2050)
  t103 = extract<55:48>(v2050)
  t104 = extract<47:40>(v2050)
  t105 = extract<39:32>(v2050)
  t106 = extract<31:24>(v2050)
  t107 = extract<23:16>(v2050)
  t108 = extract<15:8>(v2050)
  t109 = extract<63:56>(v2056)
  t110 = extract<55:48>(v2056)
  t111 = extract<47:40>(v2056)
  t112 = extract<39:32>(v2056)
  t113 = extract<31:24>(v2056)
  t114 = extract<23:16>(v2056)
  t115 = extract<15:8>(v2056)
  t116 = extract<63:56>(v2048)
  t117 = extract<55:48>(v2048)
  t118 = extract<47:40>(v2048)
  t119 = extract<39:32>(v2048)
  t120 = extract<31:24>(v2048)
  t121 = extract<23:16>(v2048)
  t122 = extract<15:8>(v2048)
  t123 = extract<63:56>(v2049)
  t124 = extract<55:48>(v2049)
  t125 = extract<47:40>(v2049)
  t126 = extract<39:32>(v2049)
  t127 = extract<31:24>(v2049)
  t128 = extract<23:16>(v2049)
  t129 = extract<15:8>(v2049)
  t130 = extract<63:56>(v2055)
  t131 = extract<55:48>(v2055)
  t132 = extract<47:40>(v2055)
  t133 = extract<39:32>(v2055)
  t134 = extract<31:24>(v2055)
  t135 = extract<23:16>(v2055)
  t136 = extract<15:8>(v2055)
  t137 = extract<63:56>(v2054)
  t138 = extract<55:48>(v2054)
  t139 = extract<47:40>(v2054)
  t140 = extract<39:32>(v2054)
  t141 = extract<31:24>(v2054)
  t142 = extract<23:16>(v2054)
  t143 = extract<15:8>(v2054)
  t144 = extract<63:56>(v2051)
  t145 = extract<55:48>(v2051)
  t146 = extract<47:40>(v2051)
  t147 = extract<39:32>(v2051)
  t148 = extract<31:24>(v2051)
  t149 = extract<23:16>(v2051)
  t150 = extract<15:8>(v2051)
  t151 = extract<63:56>(v2247)
  t152 = extract<55:48>(v2247)
  t153 = extract<47:40>(v2247)
  t154 = extract<39:32>(v2247)
  t155 = extract<31:24>(v2247)
  t156 = extract<23:16>(v2247)
  t157 = extract<15:8>(v2247)
  t158 = extract<63:56>(v2058)
  t159 = extract<55:48>(v2058)
  t160 = extract<47:40>(v2058)
  t161 = extract<39:32>(v2058)
  t162 = extract<31:24>(v2058)
  t163 = extract<23:16>(v2058)
  t164 = extract<15:8>(v2058)
  t165 = extract<63:56>(v2053)
  t166 = extract<55:48>(v2053)
  t167 = extract<47:40>(v2053)
  t168 = extract<39:32>(v2053)
  t169 = extract<31:24>(v2053)
  t170 = extract<23:16>(v2053)
  t171 = extract<15:8>(v2053)
  t172 = extract<63:56>(v2057)
  t173 = extract<55:48>(v2057)
  t174 = extract<47:40>(v2057)
  t175 = extract<39:32>(v2057)
  t176 = extract<31:24>(v2057)
  t177 = extract<23:16>(v2057)
  t178 = extract<15:8>(v2057)
  t179 = extract<63:56>(v4005)
  t180 = extract<55:48>(v4005)
  t181 = extract<47:40>(v4005)
  t182 = extract<39:32>(v4005)
  t183 = extract<31:24>(v4005)
  t184 = extract<23:16>(v4005)
  t185 = extract<15:8>(v4005)
  t186 = extract<63:56>(v4028)
  t187 = extract<55:48>(v4028)
  t188 = extract<47:40>(v4028)
  t189 = extract<39:32>(v4028)
  t190 = extract<31:24>(v4028)
  t191 = extract<23:16>(v4028)
  t192 = extract<15:8>(v4028)
  t193 = extract<63:56>(v4146)
  t194 = extract<55:48>(v4146)
  t195 = extract<47:40>(v4146)
  t196 = extract<39:32>(v4146)
  t197 = extract<31:24>(v4146)
  t198 = extract<23:16>(v4146)
  t199 = extract<15:8>(v4146)
  t200 = extract<63:56>(v4161)
  t201 = extract<55:48>(v4161)
  t202 = extract<47:40>(v4161)
  t203 = extract<39:32>(v4161)
  t204 = extract<31:24>(v4161)
  t205 = extract<23:16>(v4161)
  t206 = extract<15:8>(v4161)
  t207 = extract<63:56>(v4174)
  t208 = extract<55:48>(v4174)
  t209 = extract<47:40>(v4174)
  t210 = extract<39:32>(v4174)
  t211 = extract<31:24>(v4174)
  t212 = extract<23:16>(v4174)
  t213 = extract<15:8>(v4174)
  t214 = extract<63:56>(v4187)
  t215 = extract<55:48>(v4187)
  t216 = extract<47:40>(v4187)
  t217 = extract<39:32>(v4187)
  t218 = extract<31:24>(v4187)
  t219 = extract<23:16>(v4187)
  t220 = extract<15:8>(v4187)
  t221 = extract<63:56>(v4213)
  t222 = extract<55:48>(v4213)
  t223 = extract<47:40>(v4213)
  t224 = extract<39:32>(v4213)
  t225 = extract<31:24>(v4213)
  t226 = extract<23:16>(v4213)
  t227 = extract<15:8>(v4213)
  t228 = extract<63:56>(v4226)
  t229 = extract<55:48>(v4226)
  t230 = extract<47:40>(v4226)
  t231 = extract<39:32>(v4226)
  t232 = extract<31:24>(v4226)
  t233 = extract<23:16>(v4226)
  t234 = extract<15:8>(v4226)
  t235 = extract<15:8>(v5886)
  t236 = extract<15:0>(v5886)
  t237 = extract<31:0>(v6647)
  t238 = (v6649 & 0x7ffffff)
  t239 = extract<31:0>((0xa8 + v6647))
  t240 = (v6660 & 0x7ffffff)
  t241 = extract<31:0>(v6673)
  t242 = (v6680 & 0x7ffffff)
  t243 = (v6663 - v6652)
  t244 = (extract<31:0>(v6673) + zext<?>(v6693))
  t245 = (0x7ffffff & v6699)
  t246 = (v6708 - v6683)
  t247 = (extract<15:0>(v6732) + zext<?>(v6741))
  t248 = zext<?>(v6793)
  t249 = extract<31:0>(v7196)
  t250 = extract<31:0>(v7252)
  t251 = extract<31:0>(v7324)
  t252 = extract<31:0>(v7396)
  t253 = (extract<31:0>(v7474) & 0x1)
  t254 = extract<63:56>(v7525)
  t255 = extract<55:48>(v7525)
  t256 = extract<47:40>(v7525)
  t257 = extract<39:32>(v7525)
  t258 = extract<31:24>(v7524)
  t259 = extract<23:16>(v7524)
  t260 = extract<15:8>(v7524)
  t261 = extract<63:56>(v9361)
  t262 = extract<55:48>(v9361)
  t263 = extract<47:40>(v9361)
  t264 = extract<39:32>(v9361)
  t265 = extract<31:24>(v9361)
  t266 = extract<23:16>(v9361)
  t267 = extract<15:8>(v9361)
  t268 = extract<63:56>(v9726)
  t269 = extract<55:48>(v9726)
  t270 = extract<47:40>(v9726)
  t271 = extract<39:32>(v9726)
  t272 = extract<31:24>(v9726)
  t273 = extract<23:16>(v9726)
  t274 = extract<15:8>(v9726)
  t275 = extract<63:56>(v10822)
  t276 = extract<55:48>(v10822)
  t277 = extract<47:40>(v10822)
  t278 = extract<39:32>(v10822)
  t279 = extract<31:24>(v10822)
  t280 = extract<23:16>(v10822)
  t281 = extract<15:8>(v10822)
  t282 = extract<63:56>(v10826)
  t283 = extract<55:48>(v10826)
  t284 = extract<47:40>(v10826)
  t285 = extract<39:32>(v10826)
  t286 = extract<31:24>(v10826)
  t287 = extract<23:16>(v10826)
  t288 = extract<15:8>(v10826)
  t289 = extract<63:56>(v10842)
  t290 = extract<55:48>(v10842)
  t291 = extract<47:40>(v10842)
  t292 = extract<39:32>(v10842)
  t293 = extract<31:24>(v10842)
  t294 = extract<23:16>(v10842)
  t295 = extract<15:8>(v10842)
  t296 = extract<63:56>(v10800)
  t297 = extract<55:48>(v10800)
  t298 = extract<47:40>(v10800)
  t299 = extract<39:32>(v10800)
  t300 = extract<31:24>(v10800)
  t301 = extract<23:16>(v10800)
  t302 = extract<15:8>(v10800)
  t303 = extract<63:56>(v10834)
  t304 = extract<55:48>(v10834)
  t305 = extract<47:40>(v10834)
  t306 = extract<39:32>(v10834)
  t307 = extract<31:24>(v10834)
  t308 = extract<23:16>(v10834)
  t309 = extract<15:8>(v10834)
  t310 = extract<7:0>(v11109)
  t311 = (0x2 * extract<7:0>(v11109))
  t312 = (0x3 * extract<7:0>(v11109))
  t313 = (0x4 * extract<7:0>(v11109))
  t314 = (0x5 * extract<7:0>(v11109))
  t315 = (0x6 * extract<7:0>(v11109))
  t316 = (0x7 * extract<7:0>(v11109))
  t317 = (0x8 * extract<7:0>(v11109))
  t318 = (0x9 * extract<7:0>(v11109))
  t319 = (0xa * extract<7:0>(v11109))
  t320 = (0xb * extract<7:0>(v11109))
  t321 = (0xc * extract<7:0>(v11109))
  t322 = (0xd * extract<7:0>(v11109))
  t323 = (0xe * extract<7:0>(v11109))
  t324 = (0xf * extract<7:0>(v11109))
  t325 = (0x10 * extract<7:0>(v11109))
  t326 = (0x11 * extract<7:0>(v11109))
  t327 = (0x12 * extract<7:0>(v11109))
  t328 = (0x13 * extract<7:0>(v11109))
  t329 = (0x14 * extract<7:0>(v11109))
  t330 = (0x15 * extract<7:0>(v11109))
  t331 = (0x16 * extract<7:0>(v11109))
  t332 = (0x17 * extract<7:0>(v11109))
  t333 = (0x18 * extract<7:0>(v11109))
  t334 = (0x19 * extract<7:0>(v11109))
  t335 = (0x1a * extract<7:0>(v11109))
  t336 = (0x1b * extract<7:0>(v11109))
  t337 = (0x1c * extract<7:0>(v11109))
  t338 = (0x1d * extract<7:0>(v11109))
  t339 = (0x1e * extract<7:0>(v11109))
  t340 = (0x1f * extract<7:0>(v11109))
  t341 = (0x20 * extract<7:0>(v11109))
  t342 = (0x21 * extract<7:0>(v11109))
  t343 = (0x22 * extract<7:0>(v11109))
  t344 = (0x23 * extract<7:0>(v11109))
  t345 = (0x24 * extract<7:0>(v11109))
  t346 = (0x25 * extract<7:0>(v11109))
  t347 = (0x26 * extract<7:0>(v11109))
  t348 = (0x27 * extract<7:0>(v11109))
  t349 = (0x28 * extract<7:0>(v11109))
  t350 = (0x29 * extract<7:0>(v11109))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1812cabb3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ffed75: mov rbp, rsp
    rbp = v2770;

    // 0x180ffed7f: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2411;

    // 0x180ffed98: mov rcx, rbx
    rcx = v2792;

    // 0x180ffedb4: mov rsi, rcx
    rsi = v2874;

    // 0x180ffedbb: or rdx, rsi
    rdx = v2814;

    // 0x180ffedbe: mov rsi, rbx
    rsi = v2792;

    // 0x180ffedc5: mov rdi, rsi
    rdi = v2900;

    // 0x180ffeded: or rdx, rsi
    rdx = v2960;

    // 0x180ffedfa: mov r8, rbx
    r8 = v2792;

    // 0x180ffedfd: xor r8, rdi
    r8 = v2974;

    // 0x180ffee04: mov rax, r8
    rax = v2985;

    // 0x180ffee0b: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180ffee1e: mov rsi, r8
    rsi = v2985;

    // 0x180ffee39: mov r9, rbx
    r9 = v2792;

    // 0x180ffee3c: xor r9, r8
    r9 = v3044;

    // 0x180ffee43: mov rax, r9
    rax = v3055;

    // 0x180ffee4a: mov r11, r9
    r11 = v3055;

    // 0x180ffee70: mov r8, rbx
    r8 = v2792;

    // 0x180ffee73: xor r8, rdi
    r8 = v3110;

    // 0x180ffee7a: mov rax, r8
    rax = v3121;

    // 0x180ffee81: mov r9, r8
    r9 = v3121;

    // 0x180ffeec0: or rcx, rax
    rcx = v3160;

    // 0x180ffeed1: mov r8, rbx
    r8 = v2792;

    // 0x180ffeed4: xor r8, rdi
    r8 = v3221;

    // 0x180ffeedb: mov rax, r8
    rax = v3232;

    // 0x180ffeee2: mov r9, r8
    r9 = v3232;

    // 0x180ffef1f: imul r14, rax
    r14 = v3317;

    // 0x180ffef5a: mov r10, rbx
    r10 = v2792;

    // 0x180ffef5d: mov rcx, rbx
    rcx = v2792;

    // 0x180ffef6b: mov rdx, rdi
    rdx = v3405;

    // 0x180ffef71: mov r8, rbx
    r8 = v2792;

    // 0x180ffef8d: xor rbx, rsi
    rbx = v3452;

    // 0x180ffef94: mov rax, rbx
    rax = v3461;

    // 0x180ffefa6: mov r9, rbx
    r9 = v3461;

    // 0x180ffefb8: or r8, rdx
    r8 = v3409;

    // 0x180ffefcc: mov rbx, r10
    rbx = v3383;

    // 0x180ffefcf: xor rbx, rsi
    rbx = v3536;

    // 0x180ffefd6: mov rax, rbx
    rax = v3547;

    // 0x180ffefdd: mov rdx, rbx
    rdx = v3547;

    // 0x180fff00c: mov rbx, r10
    rbx = v3383;

    // 0x180fff00f: xor rbx, r9
    rbx = v3607;

    // 0x180fff016: mov rax, rbx
    rax = v3618;

    // 0x180fff01d: mov r13, rbx
    r13 = v3618;

    // 0x180fff06e: mov rax, r10
    rax = v3383;

    // 0x180fff071: xor rax, r12
    rax = v3719;

    // 0x180fff078: mov rsi, rax
    rsi = v3730;

    // 0x180fff07f: mov r9, rax
    r9 = v3730;

    // 0x180fff0b3: mov r13, rax
    r13 = v3795;

    // 0x180fff0bd: add r8, rbx
    r8 = v3819;

    // 0x180fff0c0: mov r12, qword ptr [rbp - 0x38]
    r12 = v3368;

    // 0x180fff0f0: mov rdx, r10
    rdx = v3383;

    // 0x180fff0f6: sub rdx, r8
    rdx = v3892;

    // 0x180fff0fd: lea rax, [r14 + r8]
    rax = v3329;

    // 0x180fff101: add rax, rdx
    rax = v3912;

    // 0x180fff128: mov r11, rsi
    r11 = v3953;

    // 0x180fff139: sub rcx, r8
    rcx = v3970;

    // 0x180fff13c: sub rcx, rdx
    rcx = v3978;

    // 0x180fff14c: mov r14, qword ptr [rbp - 0x128]
    r14 = v2673;

    // 0x180fff153: mov rdx, qword ptr [r14 + 0x178]
    rdx = v2057;

    // 0x180fff161: sub rdx, r9
    rdx = t1;

    // 0x180fff16e: add rdx, rsi
    rdx = t2;

    // 0x180fff17c: mov r8, r10
    r8 = v3383;

    // 0x180fff189: sub r8, rdx
    r8 = v4053;

    // 0x180fff1a7: add rdx, rsi
    rdx = v4094;

    // 0x180fff1aa: add rdx, r8
    rdx = v4113;

    // 0x180fff1b1: mov rsi, qword ptr [r14]
    rsi = v2710;

    // 0x180fff1bb: mov rsi, qword ptr [r14 + 8]
    rsi = v2059;

    // 0x180fff1c6: mov r9, qword ptr [r14 + 0x50]
    r9 = v2234;

    // 0x180fff1ca: mov rsi, qword ptr [r14 + 0x78]
    rsi = v2048;

    // 0x180fff1d5: mov rsi, qword ptr [r14 + 0x80]
    rsi = v2049;

    // 0x180fff1e3: mov rsi, qword ptr [r14 + 0xb8]
    rsi = v2054;

    // 0x180fff1f1: mov rsi, qword ptr [r14 + 0xc0]
    rsi = v2398;

    // 0x180fff1ff: mov rsi, qword ptr [r14 + 0xf0]
    rsi = v2247;

    // 0x180fff20d: mov rsi, qword ptr [r14 + 0x120]
    rsi = v2058;

    // 0x180fff27a: sub rcx, r10
    rcx = v4328;

    // 0x180fff27d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3297;

    // 0x180fff281: imul rdx, rcx
    rdx = v4330;

    // 0x180fff28c: add rdx, r10
    rdx = v4340;

    // 0x180fff29d: mov rsi, r10
    rsi = v3383;

    // 0x180fff2aa: mov r14, r10
    r14 = v3383;

    // 0x180fff2c5: add rdi, rax
    rdi = v4431;

    // 0x180fff2d2: add rdx, rcx
    rdx = v4356;

    // 0x180fff2d5: sub rdi, rcx
    rdi = v4439;

    // 0x180fff2d8: sub rax, rcx
    rax = v4449;

    // 0x180fff2e3: add rdx, rdi
    rdx = v4457;

    // 0x180fff2e6: sub rax, rdi
    rax = v4473;

    // 0x180fff31b: mov r15, r10
    r15 = v3383;

    // 0x180fff31e: mov rcx, r10
    rcx = v3383;

    // 0x180fff321: mov rsi, r9
    rsi = v4159;

    // 0x180fff335: sub rcx, r8
    rcx = v4599;

    // 0x180fff348: add rdi, r8
    rdi = v4625;

    // 0x180fff35c: add rcx, r9
    rcx = v4643;

    // 0x180fff372: mov r10, qword ptr [rbp - 0x30]
    r10 = v2823;

    // 0x180fff384: or rdi, r8
    rdi = v4671;

    // 0x180fff38e: mov r11, qword ptr [rbp - 0x28]
    r11 = v2900;

    // 0x180fff3aa: or rdi, r8
    rdi = v4750;

    // 0x180fff3b4: mov r13, r8
    r13 = v4764;

    // 0x180fff3ba: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3297;

    // 0x180fff3be: imul r13, rbx
    r13 = v4768;

    // 0x180fff3e1: mov r9, qword ptr [rbp - 0x10]
    r9 = v3418;

    // 0x180fff3f1: or r9, rdi
    r9 = v4805;

    // 0x180fff3f4: mov rax, r8
    rax = v4764;

    // 0x180fff402: add r9, rax
    r9 = v4869;

    // 0x180fff405: mov rsi, r12
    rsi = v3835;

    // 0x180fff416: add r13, r9
    r13 = v4782;

    // 0x180fff419: sub rcx, r9
    rcx = v4893;

    // 0x180fff41c: mov rax, qword ptr [rbp - 0x50]
    rax = v2998;

    // 0x180fff430: mov r12, qword ptr [rbp - 0x78]
    r12 = v3888;

    // 0x180fff455: or rdx, rdi
    rdx = v4981;

    // 0x180fff476: or rdx, rdi
    rdx = v5056;

    // 0x180fff479: mov rsi, r8
    rsi = v4764;

    // 0x180fff47c: mov r11, r8
    r11 = v4764;

    // 0x180fff482: imul r11, rbx
    r11 = v5074;

    // 0x180fff4a1: mov r8, qword ptr [rbp - 0x40]
    r8 = v3387;

    // 0x180fff4a8: mov r9, qword ptr [rbp - 0x10]
    r9 = v3418;

    // 0x180fff4ba: or rdi, rdx
    rdi = v5109;

    // 0x180fff4c0: mov r13, qword ptr [rbp - 0x68]
    r13 = v3795;

    // 0x180fff4cb: add rdi, rsi
    rdi = v5170;

    // 0x180fff4ce: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3368;

    // 0x180fff4dd: mov rax, rbx
    rax = v5192;

    // 0x180fff4e3: add r11, rdi
    r11 = v5086;

    // 0x180fff4e6: sub rax, rdi
    rax = v5196;

    // 0x180fff4e9: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2998;

    // 0x180fff51a: mov rcx, rax
    rcx = v5285;

    // 0x180fff52d: mov r15, r8
    r15 = v5116;

    // 0x180fff533: mov r8, r9
    r8 = v5126;

    // 0x180fff53d: or rdi, rcx
    rdi = v5291;

    // 0x180fff544: mov rcx, rdi
    rcx = v5327;

    // 0x180fff551: mov rdx, r11
    rdx = v5355;

    // 0x180fff55b: add rdx, rcx
    rdx = v5347;

    // 0x180fff580: add rax, rcx
    rax = v5417;

    // 0x180fff583: sub rax, rdx
    rax = v5425;

    // 0x180fff586: mov r10, r12
    r10 = v4963;

    // 0x180fff58d: add rax, rdx
    rax = v5379;

    // 0x180fff59a: mov r12, qword ptr [rbp - 0x50]
    r12 = v2998;

    // 0x180fff5a1: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4580;

    // 0x180fff5cd: mov r9, r10
    r9 = v5441;

    // 0x180fff5d0: add rdx, rdi
    rdx = v5496;

    // 0x180fff5d3: lea rcx, [rax + rbp]
    rcx = v2782;

    // 0x180fff5e1: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3953;

    // 0x180fff5ed: mov r10, qword ptr [rbp - 0x100]
    r10 = v4563;

    // 0x180fff613: or rdx, rax
    rdx = v5559;

    // 0x180fff627: add rdx, r11
    rdx = v5591;

    // 0x180fff62a: sub rcx, r11
    rcx = v5612;

    // 0x180fff639: imul rcx, rax
    rcx = v5628;

    // 0x180fff682: mov r11, r8
    r11 = v5310;

    // 0x180fff692: or r9, rdi
    r9 = v5699;

    // 0x180fff6a3: mov rbx, r13
    rbx = v5164;

    // 0x180fff6ad: mov rdx, r8
    rdx = v5775;

    // 0x180fff6b3: lea rdi, [rcx + r9]
    rdi = v5752;

    // 0x180fff6b7: sub rdx, rcx
    rdx = v5779;

    // 0x180fff6ba: imul rdx, rax
    rdx = v5789;

    // 0x180fff6cd: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4790;

    // 0x180fff6e6: or r14, rcx
    r14 = v5824;

    // 0x180fff6e9: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3858;

    // 0x180fff6ed: or rcx, rsi
    rcx = v5861;

    // 0x180fff6f0: mov rax, rsi
    rax = v5536;

    // 0x180fff6f3: mov rdx, r8
    rdx = v5775;

    // 0x180fff6f9: imul rdx, rcx
    rdx = v5874;

    // 0x180fff6fd: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4005;

    // 0x180fff709: mov r15, r10
    r15 = v5553;

    // 0x180fff71f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2823;

    // 0x180fff725: mov rdx, rsi
    rdx = v5925;

    // 0x180fff72c: or rdi, rdx
    rdi = v5899;

    // 0x180fff750: or rdi, rdx
    rdi = v5982;

    // 0x180fff753: mov rcx, rdi
    rcx = v5996;

    // 0x180fff759: mov r8, rcx
    r8 = v6005;

    // 0x180fff76a: mov rcx, r9
    rcx = v6026;

    // 0x180fff770: mov r10, rdi
    r10 = v5996;

    // 0x180fff777: imul rcx, qword ptr [rbp - 0x18]
    rcx = v6030;

    // 0x180fff79b: or rdi, rdx
    rdi = v6059;

    // 0x180fff79e: mov rdx, r9
    rdx = v6026;

    // 0x180fff7a8: add rdx, rdi
    rdx = v6091;

    // 0x180fff7ab: mov rdi, r8
    rdi = v6013;

    // 0x180fff7b4: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3368;

    // 0x180fff7c9: add r8, qword ptr [rbp - 0x120]
    r8 = t3;

    // 0x180fff7d0: add r8, rdi
    r8 = t4;

    // 0x180fff7d3: sub r8, rdx
    r8 = v6161;

    // 0x180fff7e0: add r9, r8
    r9 = t5;

    // 0x180fff7e7: add r8, rdx
    r8 = v6187;

    // 0x180fff7f4: sub rdi, rdx
    rdi = v6199;

    // 0x180fff7f7: mov r13, qword ptr [rbp - 0x78]
    r13 = v3888;

    // 0x180fff7ff: add r8, r9
    r8 = v6189;

    // 0x180fff802: sub rdi, r9
    rdi = v6207;

    // 0x180fff81f: mov r11, qword ptr [rbp - 0x110]
    r11 = v4159;

    // 0x180fff83d: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4580;

    // 0x180fff844: sub rdx, r9
    rdx = v6289;

    // 0x180fff857: add rcx, r9
    rcx = v6315;

    // 0x180fff86b: add rdx, r10
    rdx = v6333;

    // 0x180fff887: mov r11, qword ptr [rbp - 0x10]
    r11 = v3418;

    // 0x180fff895: or rsi, rcx
    rsi = v6361;

    // 0x180fff8a6: mov rcx, r15
    rcx = v6411;

    // 0x180fff8ac: mov r14, rbx
    r14 = v5773;

    // 0x180fff8ba: mov r10, rbx
    r10 = v6429;

    // 0x180fff8c0: sub r10, rcx
    r10 = v6433;

    // 0x180fff8c3: mov rax, qword ptr [rbp - 0xc0]
    rax = v5645;

    // 0x180fff8ca: imul r10, rax
    r10 = v6441;

    // 0x180fff8de: or r11, r9
    r11 = v6404;

    // 0x180fff8e5: mov rdx, r15
    rdx = v6411;

    // 0x180fff8f3: mov rdi, rbx
    rdi = v6429;

    // 0x180fff8f9: sub rdi, rdx
    rdi = v6534;

    // 0x180fff8fc: imul rdi, rax
    rdi = v6542;

    // 0x180fff93d: mov r15, qword ptr [rbp - 0xe0]
    r15 = v4200;

    // 0x180fff94d: sub rbx, rax
    rbx = v6625;

    // 0x180fff95a: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4187;

    // 0x180fff961: mov r14d, edi
    r14 = t6;

    // 0x180fff964: and r14d, r11d
    r14 = t7;

    // 0x180fff967: lea edx, [rdi + 0xa8]
    rdx = t8;

    // 0x180fff96d: and edx, r11d
    rdx = t9;

    // 0x180fff970: mov r12, rdi
    r12 = v6647;

    // 0x180fff973: shr r12, 0x1b
    r12 = t10;

    // 0x180fff977: mov r13d, r12d
    r13 = t11;

    // 0x180fff97a: and r13d, r11d
    r13 = t12;

    // 0x180fff980: adc r12d, 0
    r12 = t13;

    // 0x180fff984: and r11d, r12d
    r11 = t14;

    // 0x180fff987: shl r12, 0x1b
    r12 = t15;

    // 0x180fff98b: or rdx, r12
    rdx = t16;

    // 0x180fff98e: mov r14, rdi
    r14 = v6647;

    // 0x180fff991: shr r14, 0x36
    r14 = t17;

    // 0x180fff998: lea rcx, [rcx + rsi]
    rcx = v6395;

    // 0x180fff99c: adc r14w, 0
    r14 = t18;

    // 0x180fff9b1: and rcx, rdx
    rcx = t19;

    // 0x180fff9b4: add rcx, r8
    rcx = t20;

    // 0x180fff9b7: movzx edx, r14w
    rdx = t21;

    // 0x180fff9bb: shl rdx, 0x36
    rdx = t22;

    // 0x180fff9bf: add rcx, rdx
    rcx = t23;

    // 0x180fff9c2: sub rcx, r9
    rcx = t24;

    // 0x180fff9c8: sub rcx, rax
    rcx = v6812;

    // 0x180fff9cb: add r9, rax
    r9 = v6820;

    // 0x180fff9ce: sub rcx, rbx
    rcx = v6828;

    // 0x180fff9d1: add r9, rbx
    r9 = v6836;

    // 0x180fff9d4: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3953;

    // 0x180fff9dc: add r9, rcx
    r9 = v6852;

    // 0x180fff9e6: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5327;

    // 0x180fff9ea: mov r11, qword ptr [rbp - 0x58]
    r11 = v5996;

    // 0x180fff9f5: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4563;

    // 0x180fff9fc: mov rax, rdi
    rax = v6908;

    // 0x180fff9ff: sbb rax, rdi
    rax = v6910;

    // 0x180fffa09: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3368;

    // 0x180fffa15: mov rdx, rcx
    rdx = v6937;

    // 0x180fffa18: add rdx, r11
    rdx = v6887;

    // 0x180fffa1b: mov rsi, rax
    rsi = v6933;

    // 0x180fffa2b: mov r12, qword ptr [rbp - 0x50]
    r12 = v2998;

    // 0x180fffa5e: sbb r10, rdi
    r10 = v7006;

    // 0x180fffa61: sub r8, rcx
    r8 = v7025;

    // 0x180fffa64: sbb r10, rax
    r10 = v7033;

    // 0x180fffa6f: add r8, rdx
    r8 = v6943;

    // 0x180fffa8d: mov rsi, rdi
    rsi = v6908;

    // 0x180fffa90: xor rsi, rdx
    rsi = v7103;

    // 0x180fffa97: mov rax, rsi
    rax = v7114;

    // 0x180fffa9e: mov r8, rsi
    r8 = v7114;

    // 0x180fffad5: mov r9, qword ptr [rbp - 0x108]
    r9 = v4187;

    // 0x180fffadc: mov r10, r9
    r10 = v7179;

    // 0x180fffadf: xor r10, r8
    r10 = t25;

    // 0x180fffae2: imul r10, r8
    r10 = t26;

    // 0x180fffae6: mov rax, r10
    rax = v7190;

    // 0x180fffae9: shr rax, 0x3c
    rax = t27;

    // 0x180fffaed: mov rdx, r10
    rdx = v7190;

    // 0x180fffaf3: shr rdx, cl
    rdx = t28;

    // 0x180fffaf6: mov ecx, eax
    rcx = t29;

    // 0x180fffaf8: shr rdx, cl
    rdx = t30;

    // 0x180fffafb: xor rdx, r10
    rdx = t31;

    // 0x180fffafe: imul rdx, r8
    rdx = t32;

    // 0x180fffb0c: mov r10, r9
    r10 = v7179;

    // 0x180fffb0f: xor r10, r8
    r10 = t33;

    // 0x180fffb12: imul r10, r8
    r10 = t34;

    // 0x180fffb16: mov rax, r10
    rax = v7246;

    // 0x180fffb19: shr rax, 0x3c
    rax = t35;

    // 0x180fffb1d: mov r11, r10
    r11 = v7246;

    // 0x180fffb23: shr r11, cl
    r11 = t36;

    // 0x180fffb26: mov ecx, eax
    rcx = t37;

    // 0x180fffb28: shr r11, cl
    r11 = t38;

    // 0x180fffb2b: xor r11, r10
    r11 = t39;

    // 0x180fffb2e: imul r11, r8
    r11 = t40;

    // 0x180fffb32: xor r11, rdx
    r11 = t41;

    // 0x180fffb3f: xor r8, r11
    r8 = t42;

    // 0x180fffb4c: mov r11, r9
    r11 = v7179;

    // 0x180fffb4f: xor r11, r10
    r11 = t43;

    // 0x180fffb52: imul r11, r10
    r11 = t44;

    // 0x180fffb56: mov rax, r11
    rax = v7318;

    // 0x180fffb59: shr rax, 0x3c
    rax = t45;

    // 0x180fffb5d: mov rbx, r11
    rbx = v7318;

    // 0x180fffb63: shr rbx, cl
    rbx = t46;

    // 0x180fffb66: mov ecx, eax
    rcx = t47;

    // 0x180fffb68: shr rbx, cl
    rbx = t48;

    // 0x180fffb6b: xor rbx, r11
    rbx = t49;

    // 0x180fffb6e: imul rbx, r10
    rbx = t50;

    // 0x180fffb72: xor rbx, rdx
    rbx = t51;

    // 0x180fffb7f: xor r10, rbx
    r10 = t52;

    // 0x180fffb8c: mov rbx, r9
    rbx = v7179;

    // 0x180fffb8f: xor rbx, r11
    rbx = t53;

    // 0x180fffb92: imul rbx, r11
    rbx = t54;

    // 0x180fffb96: mov rax, rbx
    rax = v7390;

    // 0x180fffb99: shr rax, 0x3c
    rax = t55;

    // 0x180fffb9d: mov r14, rbx
    r14 = v7390;

    // 0x180fffba3: shr r14, cl
    r14 = t56;

    // 0x180fffba6: mov ecx, eax
    rcx = t57;

    // 0x180fffba8: shr r14, cl
    r14 = t58;

    // 0x180fffbab: or r10, r8
    r10 = t59;

    // 0x180fffbae: xor r14, rbx
    r14 = t60;

    // 0x180fffbb1: imul r14, r11
    r14 = t61;

    // 0x180fffbb5: xor r14, rdx
    r14 = t62;

    // 0x180fffbc2: xor rax, r14
    rax = t63;

    // 0x180fffbc7: or rax, r10
    rax = t64;

    // 0x180fffbca: setne cl
    rcx = t65;

    // 0x180fffbcd: mov r9, rcx
    r9 = v7472;

    // 0x180fffbda: mov r10, rdi
    r10 = v6908;

    // 0x180fffbdd: mov r11, rdi
    r11 = v6908;

    // 0x180fffbe0: xor r11, r8
    r11 = v7476;

    // 0x180fffbe7: mov rax, r11
    rax = v7489;

    // 0x180fffbee: mov rdx, r11
    rdx = v7489;

    // 0x180fffc02: and r9d, dword ptr [rbp - 0x18]
    r9 = t66;

    // 0x180fffc17: mov r14, r10
    r14 = v7478;

    // 0x180fffc1a: mov r13, r10
    r13 = v7478;

    // 0x180fffc1d: xor r14, rbx
    r14 = v7543;

    // 0x180fffc24: mov rax, r14
    rax = v7556;

    // 0x180fffc2b: mov r10, r14
    r10 = v7556;

    // 0x180fffc54: sub r8, rsi
    r8 = v7615;

    // 0x180fffc61: mov r15, r12
    r15 = v6963;

    // 0x180fffc64: mov r12, qword ptr [rbp - 0x38]
    r12 = v3368;

    // 0x180fffc9b: mov r11, r13
    r11 = v7547;

    // 0x180fffc9e: xor r11, rdx
    r11 = v7696;

    // 0x180fffca5: mov rax, r11
    rax = v7707;

    // 0x180fffcac: mov rbx, r11
    rbx = v7707;

    // 0x180fffcee: mov rbx, r13
    rbx = v7547;

    // 0x180fffcf1: xor rbx, r11
    rbx = v7795;

    // 0x180fffcf8: mov rax, rbx
    rax = v7806;

    // 0x180fffcff: mov r14, rbx
    r14 = v7806;

    // 0x180fffd0c: mov rax, qword ptr [rbp - 0x10]
    rax = v6489;

    // 0x180fffd10: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6517;

    // 0x180fffd14: add rax, rcx
    rax = v7839;

    // 0x180fffd17: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6550;

    // 0x180fffd4c: mov r11, rax
    r11 = v7920;

    // 0x180fffd5d: mov r9, r13
    r9 = v7547;

    // 0x180fffd60: xor r9, rdx
    r9 = v7940;

    // 0x180fffd67: mov rax, r9
    rax = v7951;

    // 0x180fffd6e: mov rbx, r9
    rbx = v7951;

    // 0x180fffd78: shr rbx, cl
    rbx = v7968;

    // 0x180fffd8c: add r8, rsi
    r8 = v7611;

    // 0x180fffd8f: mov rax, rbx
    rax = v7995;

    // 0x180fffd92: sub rax, r8
    rax = v8021;

    // 0x180fffda6: add rcx, r8
    rcx = v8013;

    // 0x180fffda9: mov r11, rcx
    r11 = v8045;

    // 0x180fffdb6: mov r8, r13
    r8 = v7547;

    // 0x180fffdb9: xor r8, rsi
    r8 = v8055;

    // 0x180fffdc0: mov rdx, r8
    rdx = v8066;

    // 0x180fffdc7: mov rdi, r15
    rdi = v7635;

    // 0x180fffdd0: mov r9, r8
    r9 = v8066;

    // 0x180fffdd5: shr r9, cl
    r9 = v8098;

    // 0x180fffdee: mov r8, r13
    r8 = v7547;

    // 0x180fffdf1: xor r8, rsi
    r8 = v8129;

    // 0x180fffdf8: mov rdx, r8
    rdx = v8140;

    // 0x180fffdff: mov r10, r8
    r10 = v8140;

    // 0x180fffe04: shr r10, cl
    r10 = v8153;

    // 0x180fffe15: mov rbx, r15
    rbx = v7635;

    // 0x180fffe18: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3888;

    // 0x180fffe29: sub rdx, r11
    rdx = v8197;

    // 0x180fffe2c: mov r15, r11
    r15 = v8053;

    // 0x180fffe3e: mov r14, rdx
    r14 = v8233;

    // 0x180fffe67: mov r10, r13
    r10 = v7547;

    // 0x180fffe6a: xor r10, r8
    r10 = v8275;

    // 0x180fffe71: mov rdx, r10
    rdx = v8286;

    // 0x180fffe78: mov r11, r10
    r11 = v8286;

    // 0x180fffe7d: shr r11, cl
    r11 = v8299;

    // 0x180fffeb9: mov r10, r13
    r10 = v7547;

    // 0x180fffebc: xor r10, rsi
    r10 = v8375;

    // 0x180fffec3: mov rdx, r10
    rdx = v8386;

    // 0x180fffeca: mov r11, r10
    r11 = v8386;

    // 0x180fffecf: shr r11, cl
    r11 = v8399;

    // 0x180ffff19: mov r10, r13
    r10 = v7547;

    // 0x180ffff1c: xor r10, r8
    r10 = v8498;

    // 0x180ffff23: mov rdx, r10
    rdx = v8509;

    // 0x180ffff2a: mov rsi, r10
    rsi = v8509;

    // 0x180ffff2f: shr rsi, cl
    rsi = v8522;

    // 0x180ffff34: shr rsi, cl
    rsi = v8526;

    // 0x180ffff3e: xor rsi, r9
    rsi = v8125;

    // 0x180ffff48: mov r8, rsi
    r8 = v8553;

    // 0x180ffff4b: sub r8, r15
    r8 = v8571;

    // 0x180ffff4e: sub r8, r14
    r8 = v8573;

    // 0x180ffff51: mov rdi, r14
    rdi = v8237;

    // 0x180ffff65: mov r9, r13
    r9 = v7547;

    // 0x180ffff68: xor r13, r15
    r13 = v8602;

    // 0x180ffff6f: mov rdx, r13
    rdx = v8613;

    // 0x180ffff76: mov r12, rbx
    r12 = v8186;

    // 0x180ffff80: mov r11, r13
    r11 = v8613;

    // 0x180ffffa4: mov rdx, r9
    rdx = v8604;

    // 0x180ffffa7: mov r14, r9
    r14 = v8604;

    // 0x180ffffaa: xor rdx, rsi
    rdx = v8675;

    // 0x180ffffb1: mov r10, rdx
    r10 = v8688;

    // 0x180ffffb8: mov r8, rdx
    r8 = v8688;

    // 0x180ffffdc: mov r15, qword ptr [rbp - 0x60]
    r15 = v3953;

    // 0x180ffffe7: add r13, qword ptr [rbp - 0x20]
    r13 = v8053;

    // 0x180fffff5: sub r10, r13
    r10 = v8768;

    // 0x18100003b: mov rdi, r9
    rdi = v8604;

    // 0x18100003e: xor rdi, rsi
    rdi = v8824;

    // 0x181000045: mov rdx, rdi
    rdx = v8835;

    // 0x18100004c: mov r11, rdi
    r11 = v8835;

    // 0x181000063: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6866;

    // 0x18100009c: mov r11, r14
    r11 = v8679;

    // 0x18100009f: xor r11, r9
    r11 = v8939;

    // 0x1810000a6: mov rdx, r11
    rdx = v8950;

    // 0x1810000ad: mov rdi, r11
    rdi = v8950;

    // 0x1810000eb: mov rdi, r14
    rdi = v8679;

    // 0x1810000ee: xor rdi, r9
    rdi = v9036;

    // 0x1810000f5: mov rsi, rdi
    rsi = v9047;

    // 0x1810000fc: mov rdx, rdi
    rdx = v9047;

    // 0x181000113: sub rdx, qword ptr [rbp - 0x20]
    rdx = v9091;

    // 0x181000117: sub rdx, qword ptr [rbp - 0x138]
    rdx = v9098;

    // 0x18100011e: sub rdx, rbx
    rdx = v9106;

    // 0x181000121: sub rdx, r10
    rdx = v9114;

    // 0x181000131: add r13, qword ptr [rbp - 0x130]
    r13 = v4133;

    // 0x181000138: add r13, r10
    r13 = v9140;

    // 0x181000153: mov r11, rdx
    r11 = v9168;

    // 0x181000156: add rcx, rax
    rcx = v9158;

    // 0x181000159: mov r8, rcx
    r8 = v9181;

    // 0x18100016a: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2998;

    // 0x181000171: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4226;

    // 0x181000178: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4213;

    // 0x18100017f: sub rcx, rsi
    rcx = t67;

    // 0x181000182: add rcx, rax
    rcx = t68;

    // 0x181000185: mov rdx, qword ptr [rbp - 0x160]
    rdx = v4161;

    // 0x18100018c: sub rdx, rsi
    rdx = t69;

    // 0x18100018f: mov r9, qword ptr [rbp - 0x18]
    r9 = v7920;

    // 0x181000193: mov rax, r9
    rax = v9243;

    // 0x18100019a: sub rcx, rax
    rcx = v9225;

    // 0x18100019d: mov rdi, rcx
    rdi = v9251;

    // 0x1810001aa: add rcx, rdi
    rcx = t70;

    // 0x1810001ad: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8220;

    // 0x1810001b5: add rcx, rax
    rcx = v9247;

    // 0x1810001b8: sub rdx, rcx
    rdx = v9235;

    // 0x1810001bb: mov rax, rdx
    rax = v9285;

    // 0x1810001be: mov r13, qword ptr [rbp - 0x10]
    r13 = v8480;

    // 0x1810001c6: add rcx, rax
    rcx = v9297;

    // 0x1810001c9: sub rdx, rax
    rdx = v9285;

    // 0x1810001cc: add rsi, rcx
    rsi = v9213;

    // 0x1810001d2: mov r10, qword ptr [rbp - 0x28]
    r10 = v8778;

    // 0x1810001da: add rsi, rcx
    rsi = v9317;

    // 0x1810001dd: mov rax, rdx
    rax = v9309;

    // 0x1810001e0: sub rax, rcx
    rax = v9347;

    // 0x1810001e7: add rax, rsi
    rax = v9339;

    // 0x1810001ea: mov r15, qword ptr [rbp - 0x128]
    r15 = v2673;

    // 0x181000222: mov r14, qword ptr [rbp - 0x40]
    r14 = v7639;

    // 0x18100022a: add rax, rcx
    rax = v9395;

    // 0x18100022d: mov r8, qword ptr [rbp - 0x168]
    r8 = v4174;

    // 0x181000234: sub r8, rax
    r8 = t71;

    // 0x181000241: add r8, rcx
    r8 = t72;

    // 0x181000244: mov rdx, r9
    rdx = v9243;

    // 0x18100024b: mov rsi, qword ptr [rbp - 0x170]
    rsi = v4146;

    // 0x181000252: sub rsi, rax
    rsi = t73;

    // 0x181000255: sub rsi, rdx
    rsi = v9471;

    // 0x181000258: add rsi, rcx
    rsi = t74;

    // 0x18100026f: sub rcx, rdx
    rcx = v9508;

    // 0x181000272: add rdx, rsi
    rdx = v9495;

    // 0x181000275: sub rcx, rsi
    rcx = v9516;

    // 0x181000278: sub r8, rdx
    r8 = v9455;

    // 0x18100027b: mov rsi, r8
    rsi = v9540;

    // 0x181000282: sub rcx, rsi
    rcx = v9532;

    // 0x181000292: add rax, rdx
    rax = v9435;

    // 0x181000295: sub r8, rsi
    r8 = v9540;

    // 0x181000298: add rax, rsi
    rax = v9572;

    // 0x18100029f: sub r8, rdi
    r8 = v9580;

    // 0x1810002a2: add rax, rdi
    rax = v9588;

    // 0x1810002bd: add rcx, r8
    rcx = v9618;

    // 0x1810002c7: mov rcx, qword ptr [rbp - 0x140]
    rcx = v8461;

    // 0x1810002d2: or rcx, qword ptr [rbp - 0x148]
    rcx = v9662;

    // 0x1810002e0: or r11, r10
    r11 = v9333;

    // 0x1810002e7: or rcx, r11
    rcx = v9676;

    // 0x1810002ea: mov rax, rcx
    rax = v9701;

    // 0x1810002f7: imul rcx, rax
    rcx = v9710;

    // 0x181000308: imul rax, qword ptr [rbp - 0x108]
    rax = v4187;

    // 0x181000310: mov r8, qword ptr [rbp - 0xd0]
    r8 = v6912;

    // 0x18100031b: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6889;

    // 0x181000323: mov r10, rbx
    r10 = v9738;

    // 0x181000326: mov r13, qword ptr [rbp - 0x58]
    r13 = v5996;

    // 0x18100032a: add r10, r13
    r10 = v9744;

    // 0x18100032d: mov r9, r8
    r9 = v9732;

    // 0x181000330: mov r14, qword ptr [rbp - 0x100]
    r14 = v4563;

    // 0x18100035d: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3888;

    // 0x181000361: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3953;

    // 0x18100036f: mov r12, qword ptr [rbp - 0xb0]
    r12 = v8926;

    // 0x181000382: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2998;

    // 0x181000388: mov r11, qword ptr [rbp - 0x10]
    r11 = v8480;

    // 0x181000391: mov rdx, qword ptr [rbp - 0x178]
    rdx = v4252;

    // 0x18100039b: mov rdi, qword ptr [rbp - 0x180]
    rdi = v4239;

    // 0x1810003ac: sub rdx, rbx
    rdx = v9867;

    // 0x1810003af: sbb rdi, r8
    rdi = v9877;

    // 0x1810003b2: mov rax, rsi
    rax = v9858;

    // 0x1810003bc: or rdi, rdx
    rdi = v9915;

    // 0x1810003bf: add rax, r10
    rax = v9746;

    // 0x1810003d3: mov r9, qword ptr [rbp - 0x188]
    r9 = v4278;

    // 0x1810003eb: mov rdi, qword ptr [rbp - 0x190]
    rdi = v4265;

    // 0x181000412: or rax, r12
    rax = v10021;

    // 0x181000419: imul rax, rdx
    rax = v9992;

    // 0x181000436: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v6005;

    // 0x18100043d: sub rdi, rbx
    rdi = v10081;

    // 0x181000440: mov rax, qword ptr [rbp - 0x18]
    rax = v7920;

    // 0x181000444: mov r8, qword ptr [rbp - 0x30]
    r8 = v8220;

    // 0x181000448: or rax, r8
    rax = v10093;

    // 0x181000459: add rdx, rdi
    rdx = v10083;

    // 0x18100045c: add rdi, r14
    rdi = v10083;

    // 0x18100045f: mov r12, r14
    r12 = v9756;

    // 0x181000466: lea rcx, [r10 + rax]
    rcx = v9746;

    // 0x18100046a: sub rdx, rax
    rdx = v10108;

    // 0x18100046d: sub rdi, rax
    rdi = v10116;

    // 0x181000474: add rcx, rdx
    rcx = v10130;

    // 0x181000477: sub rdi, rdx
    rdi = v10140;

    // 0x18100047a: mov r11, qword ptr [rbp - 0x70]
    r11 = v9683;

    // 0x181000482: add rdi, rcx
    rdi = v10152;

    // 0x18100048f: mov r9, r14
    r9 = v9756;

    // 0x181000492: xor r9, rdx
    r9 = v10182;

    // 0x181000499: mov rax, r9
    rax = v10193;

    // 0x1810004a0: mov r10, r9
    r10 = v10193;

    // 0x1810004c3: mov rbx, r14
    rbx = v9756;

    // 0x1810004c6: xor rbx, rdi
    rbx = v10239;

    // 0x1810004cd: mov rax, rbx
    rax = v10250;

    // 0x1810004d4: mov r14, rbx
    r14 = v10250;

    // 0x18100051c: mov r9, qword ptr [rbp - 0x40]
    r9 = v7639;

    // 0x181000520: mov rax, r9
    rax = v10343;

    // 0x181000523: or rax, r8
    rax = v10093;

    // 0x181000526: mov r10, r8
    r10 = v10093;

    // 0x181000529: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8480;

    // 0x18100052d: or rax, rdi
    rax = v10356;

    // 0x181000530: or rax, r11
    rax = v10168;

    // 0x181000533: mov r8, qword ptr [rbp - 0x18]
    r8 = v7920;

    // 0x181000537: or rax, r8
    rax = v10372;

    // 0x18100053a: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v4028;

    // 0x181000541: sub rdx, rcx
    rdx = v10381;

    // 0x181000548: add rcx, qword ptr [rbp - 0x1b0]
    rcx = v4094;

    // 0x18100054f: add rcx, rdx
    rcx = v10395;

    // 0x181000559: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v4304;

    // 0x181000560: sub rdx, r12
    rdx = v10422;

    // 0x181000563: mov rax, qword ptr [rbp - 0x1a8]
    rax = v4291;

    // 0x18100056f: sbb rax, rcx
    rax = v10432;

    // 0x181000576: mov rcx, rax
    rcx = v10444;

    // 0x181000579: mov rax, rsi
    rax = v9858;

    // 0x18100057f: or rdx, rcx
    rdx = v10448;

    // 0x181000582: add rax, r12
    rax = v10124;

    // 0x181000597: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4133;

    // 0x18100059e: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7995;

    // 0x1810005b5: mov rsi, rcx
    rsi = v10506;

    // 0x1810005c9: add rcx, rax
    rcx = v10528;

    // 0x1810005f8: mov rdx, r9
    rdx = v10343;

    // 0x181000617: add rcx, rdx
    rcx = v10602;

    // 0x18100061e: sub rdx, rcx
    rdx = v10598;

    // 0x181000621: mov r9, rdx
    r9 = v10616;

    // 0x18100062e: add rdx, r9
    rdx = v10626;

    // 0x181000635: sub r9, rdx
    r9 = v10624;

    // 0x181000642: add rsi, r9
    rsi = v10648;

    // 0x181000649: sub r9, rsi
    r9 = v10640;

    // 0x181000656: add rdi, r9
    rdi = v10670;

    // 0x18100065e: sub r9, rdi
    r9 = v10662;

    // 0x18100066b: add r8, r9
    r8 = v10692;

    // 0x181000676: add rax, qword ptr [rbp - 0x110]
    rax = v4159;

    // 0x18100067d: add rax, rcx
    rax = v10706;

    // 0x181000680: add rax, rdx
    rax = v10714;

    // 0x181000683: add rax, rsi
    rax = v10722;

    // 0x181000686: add rax, rdi
    rax = v10730;

    // 0x181000689: add rax, r8
    rax = v10738;

    // 0x18100069d: mov r12, r15
    r12 = v9369;

    // 0x1810006a7: pop rbp
    rbp = v2057;

    // 0x1803a1255: mov rsp, r12
    rsp = v10772;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9361;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9641;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9726;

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
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x10;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10174;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v10403;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v10816;

    // 0x180185aa0: mov rbx, rcx
    rbx = v10814;

    // 0x180185aad: mov rdx, rcx
    rdx = v10814;

    // 0x180185ab0: imul rdx, rax
    rdx = t75;

    // 0x180185ab4: mov r15, rdx
    r15 = v10966;

    // 0x180185ab7: shr r15, 0x20
    r15 = t76;

    // 0x180185abb: mov rcx, rdx
    rcx = v10966;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t77;

    // 0x180185ac2: shr r15, cl
    r15 = t78;

    // 0x180185ac5: xor r15, rdx
    r15 = t79;

    // 0x180185ac8: imul r15, rax
    r15 = t80;

    // 0x180185acc: xor r15, rbx
    r15 = t81;

    // 0x180185ad9: imul rax, r15
    rax = t82;

    // 0x180185ae4: neg rax
    rax = t83;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t84;

    // 0x180185b00: neg rax
    rax = t85;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t86;

    // 0x180185b1c: neg rax
    rax = t87;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t88;

    // 0x180185b38: neg rax
    rax = t89;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t90;

    // 0x180185b57: xor r8, rbx
    r8 = t91;

    // 0x180185b5a: xor r8, rax
    r8 = t92;

    // 0x180185b67: imul rax, r15
    rax = t93;

    // 0x180185b72: sub r9, rax
    r9 = t94;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t95;
    *(uint8_t*)0x7fff001fee4e = t96;
    *(uint8_t*)0x7fff001fee4d = t97;
    *(uint8_t*)0x7fff001fee4c = t98;
    *(uint8_t*)0x7fff001fee4b = t99;
    *(uint8_t*)0x7fff001fee4a = t100;
    *(uint8_t*)0x7fff001fee49 = t101;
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
    *(uint8_t*)0x7fff001fee7f = t102;
    *(uint8_t*)0x7fff001fee7e = t103;
    *(uint8_t*)0x7fff001fee7d = t104;
    *(uint8_t*)0x7fff001fee7c = t105;
    *(uint8_t*)0x7fff001fee7b = t106;
    *(uint8_t*)0x7fff001fee7a = t107;
    *(uint8_t*)0x7fff001fee79 = t108;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t109;
    *(uint8_t*)0x7fff001fee26 = t110;
    *(uint8_t*)0x7fff001fee25 = t111;
    *(uint8_t*)0x7fff001fee24 = t112;
    *(uint8_t*)0x7fff001fee23 = t113;
    *(uint8_t*)0x7fff001fee22 = t114;
    *(uint8_t*)0x7fff001fee21 = t115;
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
    *(uint8_t*)0x7fff001feebf = t116;
    *(uint8_t*)0x7fff001feebe = t117;
    *(uint8_t*)0x7fff001feebd = t118;
    *(uint8_t*)0x7fff001feebc = t119;
    *(uint8_t*)0x7fff001feebb = t120;
    *(uint8_t*)0x7fff001feeba = t121;
    *(uint8_t*)0x7fff001feeb9 = t122;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t123;
    *(uint8_t*)0x7fff001feec6 = t124;
    *(uint8_t*)0x7fff001feec5 = t125;
    *(uint8_t*)0x7fff001feec4 = t126;
    *(uint8_t*)0x7fff001feec3 = t127;
    *(uint8_t*)0x7fff001feec2 = t128;
    *(uint8_t*)0x7fff001feec1 = t129;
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
    *(uint8_t*)0x7fff001feee7 = t130;
    *(uint8_t*)0x7fff001feee6 = t131;
    *(uint8_t*)0x7fff001feee5 = t132;
    *(uint8_t*)0x7fff001feee4 = t133;
    *(uint8_t*)0x7fff001feee3 = t134;
    *(uint8_t*)0x7fff001feee2 = t135;
    *(uint8_t*)0x7fff001feee1 = t136;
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
    *(uint8_t*)0x7fff001feeff = t137;
    *(uint8_t*)0x7fff001feefe = t138;
    *(uint8_t*)0x7fff001feefd = t139;
    *(uint8_t*)0x7fff001feefc = t140;
    *(uint8_t*)0x7fff001feefb = t141;
    *(uint8_t*)0x7fff001feefa = t142;
    *(uint8_t*)0x7fff001feef9 = t143;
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
    *(uint8_t*)0x7fff001fef0f = t144;
    *(uint8_t*)0x7fff001fef0e = t145;
    *(uint8_t*)0x7fff001fef0d = t146;
    *(uint8_t*)0x7fff001fef0c = t147;
    *(uint8_t*)0x7fff001fef0b = t148;
    *(uint8_t*)0x7fff001fef0a = t149;
    *(uint8_t*)0x7fff001fef09 = t150;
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
    *(uint8_t*)0x7fff001fef37 = t151;
    *(uint8_t*)0x7fff001fef36 = t152;
    *(uint8_t*)0x7fff001fef35 = t153;
    *(uint8_t*)0x7fff001fef34 = t154;
    *(uint8_t*)0x7fff001fef33 = t155;
    *(uint8_t*)0x7fff001fef32 = t156;
    *(uint8_t*)0x7fff001fef31 = t157;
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
    *(uint8_t*)0x7fff001fef67 = t158;
    *(uint8_t*)0x7fff001fef66 = t159;
    *(uint8_t*)0x7fff001fef65 = t160;
    *(uint8_t*)0x7fff001fef64 = t161;
    *(uint8_t*)0x7fff001fef63 = t162;
    *(uint8_t*)0x7fff001fef62 = t163;
    *(uint8_t*)0x7fff001fef61 = t164;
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
    *(uint8_t*)0x7fff001fef7f = t165;
    *(uint8_t*)0x7fff001fef7e = t166;
    *(uint8_t*)0x7fff001fef7d = t167;
    *(uint8_t*)0x7fff001fef7c = t168;
    *(uint8_t*)0x7fff001fef7b = t169;
    *(uint8_t*)0x7fff001fef7a = t170;
    *(uint8_t*)0x7fff001fef79 = t171;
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
    *(uint8_t*)0x7fff001fefbf = t172;
    *(uint8_t*)0x7fff001fefbe = t173;
    *(uint8_t*)0x7fff001fefbd = t174;
    *(uint8_t*)0x7fff001fefbc = t175;
    *(uint8_t*)0x7fff001fefbb = t176;
    *(uint8_t*)0x7fff001fefba = t177;
    *(uint8_t*)0x7fff001fefb9 = t178;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d6509: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1812cabc4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1812cabd5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ffed74: push rbp
    *(uint8_t*)0x7fff001fee37 = t172;
    *(uint8_t*)0x7fff001fee36 = t173;
    *(uint8_t*)0x7fff001fee35 = t174;
    *(uint8_t*)0x7fff001fee34 = t175;
    *(uint8_t*)0x7fff001fee33 = t176;
    *(uint8_t*)0x7fff001fee32 = t177;
    *(uint8_t*)0x7fff001fee31 = t178;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ffed90: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x180ffeda1: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2823;

    // 0x180ffeda7: mov dword ptr [rbp - 0x58], edi
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x180ffedac: cmp edx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ffedc8: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2900;

    // 0x180ffedce: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ffee84: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = 0x20;

    // 0x180ffeeaa: mov qword ptr [rbp - 0xf0], r11
    *(uint64_t*)0x7fff001fed40 = v3099;

    // 0x180ffef04: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ffef11: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3297;

    // 0x180ffef30: cmp r15, rax
    *(bytes<0>*)<sym> = 0xffb824f63ec45f2f;

    // 0x180ffef46: cmp r15, rax
    *(bytes<0>*)<sym> = 0xffb824f63ec45f30;

    // 0x180ffef4c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3368;

    // 0x180ffef63: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3387;

    // 0x180ffef78: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3418;

    // 0x180ffef7c: cmp rdx, rcx
    *(bytes<0>*)<sym> = v3409;

    // 0x180fff05d: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x180fff0a1: cmp r9, rax
    *(bytes<0>*)<sym> = 0x902bfae4a3df3369;

    // 0x180fff0b6: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3795;

    // 0x180fff0d4: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb709c17dd6504ded;

    // 0x180fff0da: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3858;

    // 0x180fff0ea: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb709c17dd6504dee;

    // 0x180fff10e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x78401f0bc1533619;

    // 0x180fff111: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180fff121: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x78401f0bc153361a;

    // 0x180fff12b: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3953;

    // 0x180fff15a: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t179;
    *(uint8_t*)0x7fff001fed5e = t180;
    *(uint8_t*)0x7fff001fed5d = t181;
    *(uint8_t*)0x7fff001fed5c = t182;
    *(uint8_t*)0x7fff001fed5b = t183;
    *(uint8_t*)0x7fff001fed5a = t184;
    *(uint8_t*)0x7fff001fed59 = t185;
    *(uint64_t*)0x7fff001fed58 = v4005;

    // 0x180fff171: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = t186;
    *(uint8_t*)0x7fff001fec7e = t187;
    *(uint8_t*)0x7fff001fec7d = t188;
    *(uint8_t*)0x7fff001fec7c = t189;
    *(uint8_t*)0x7fff001fec7b = t190;
    *(uint8_t*)0x7fff001fec7a = t191;
    *(uint8_t*)0x7fff001fec79 = t192;
    *(uint64_t*)0x7fff001fec78 = v4028;

    // 0x180fff182: mov qword ptr [rbp - 0x198], r9
    *(uint8_t*)0x7fff001fec9f = 0x2a;
    *(uint8_t*)0x7fff001fec9e = 0x23;
    *(uint8_t*)0x7fff001fec9d = 0xfc;
    *(uint8_t*)0x7fff001fec9c = 0xcf;
    *(uint8_t*)0x7fff001fec9b = 0x90;
    *(uint8_t*)0x7fff001fec9a = 0x98;
    *(uint8_t*)0x7fff001fec99 = 0xc6;
    *(uint64_t*)0x7fff001fec98 = v3996;

    // 0x180fff1a0: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x1;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4094;

    // 0x180fff1b4: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x1d;
    *(uint8_t*)0x7fff001fed06 = 0x18;
    *(uint8_t*)0x7fff001fed05 = 0x8e;
    *(uint8_t*)0x7fff001fed04 = 0xe;
    *(uint8_t*)0x7fff001fed03 = 0x93;
    *(uint8_t*)0x7fff001fed02 = 0x55;
    *(uint8_t*)0x7fff001fed01 = 0xa3;
    *(uint64_t*)0x7fff001fed00 = v4133;

    // 0x180fff1bf: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t193;
    *(uint8_t*)0x7fff001fecc6 = t194;
    *(uint8_t*)0x7fff001fecc5 = t195;
    *(uint8_t*)0x7fff001fecc4 = t196;
    *(uint8_t*)0x7fff001fecc3 = t197;
    *(uint8_t*)0x7fff001fecc2 = t198;
    *(uint8_t*)0x7fff001fecc1 = t199;
    *(uint64_t*)0x7fff001fecc0 = v4146;

    // 0x180fff1ce: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t200;
    *(uint8_t*)0x7fff001fecd6 = t201;
    *(uint8_t*)0x7fff001fecd5 = t202;
    *(uint8_t*)0x7fff001fecd4 = t203;
    *(uint8_t*)0x7fff001fecd3 = t204;
    *(uint8_t*)0x7fff001fecd2 = t205;
    *(uint8_t*)0x7fff001fecd1 = t206;
    *(uint64_t*)0x7fff001fecd0 = v4161;

    // 0x180fff1dc: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t207;
    *(uint8_t*)0x7fff001fecce = t208;
    *(uint8_t*)0x7fff001feccd = t209;
    *(uint8_t*)0x7fff001feccc = t210;
    *(uint8_t*)0x7fff001feccb = t211;
    *(uint8_t*)0x7fff001fecca = t212;
    *(uint8_t*)0x7fff001fecc9 = t213;
    *(uint64_t*)0x7fff001fecc8 = v4174;

    // 0x180fff1ea: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t214;
    *(uint8_t*)0x7fff001fed2e = t215;
    *(uint8_t*)0x7fff001fed2d = t216;
    *(uint8_t*)0x7fff001fed2c = t217;
    *(uint8_t*)0x7fff001fed2b = t218;
    *(uint8_t*)0x7fff001fed2a = t219;
    *(uint8_t*)0x7fff001fed29 = t220;
    *(uint64_t*)0x7fff001fed28 = v4187;

    // 0x180fff1f8: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v4200;

    // 0x180fff206: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t221;
    *(uint8_t*)0x7fff001fed16 = t222;
    *(uint8_t*)0x7fff001fed15 = t223;
    *(uint8_t*)0x7fff001fed14 = t224;
    *(uint8_t*)0x7fff001fed13 = t225;
    *(uint8_t*)0x7fff001fed12 = t226;
    *(uint8_t*)0x7fff001fed11 = t227;
    *(uint64_t*)0x7fff001fed10 = v4213;

    // 0x180fff214: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t228;
    *(uint8_t*)0x7fff001fecde = t229;
    *(uint8_t*)0x7fff001fecdd = t230;
    *(uint8_t*)0x7fff001fecdc = t231;
    *(uint8_t*)0x7fff001fecdb = t232;
    *(uint8_t*)0x7fff001fecda = t233;
    *(uint8_t*)0x7fff001fecd9 = t234;
    *(uint64_t*)0x7fff001fecd8 = v4226;

    // 0x180fff222: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4239;

    // 0x180fff230: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4252;

    // 0x180fff23e: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4265;

    // 0x180fff24c: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4278;

    // 0x180fff25a: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4291;

    // 0x180fff268: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4304;

    // 0x180fff26f: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fed90 = v4121;

    // 0x180fff2a3: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v4372;

    // 0x180fff2b4: cmp rdi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fff2db: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3888;

    // 0x180fff2f3: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x16;
    *(uint8_t*)0x7fff001fede6 = 0xf6;
    *(uint8_t*)0x7fff001fede5 = 0xd0;
    *(uint8_t*)0x7fff001fede4 = 0x82;
    *(uint8_t*)0x7fff001fede3 = 0x6b;
    *(uint8_t*)0x7fff001fede2 = 0xd;
    *(uint8_t*)0x7fff001fede1 = 0xb8;
    *(uint64_t*)0x7fff001fede0 = v2998;

    // 0x180fff324: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xb6;
    *(uint64_t*)0x7fff001fed20 = v4159;

    // 0x180fff32e: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4580;

    // 0x180fff36f: cmp edi, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0x18;

    // 0x180fff38a: cmp r9d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fff3c9: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v4790;

    // 0x180fff3dd: cmp rdi, qword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = v4805;

    // 0x180fff3e9: mov qword ptr [rax + rdx], rcx
    *(uint64_t*)0x7fff001fed90 = v4655;

    // 0x180fff445: cmp edx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0x1c;

    // 0x180fff45b: cmp r9d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fff48d: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4563;

    // 0x180fff4a5: cmp rdx, r8
    *(bytes<0>*)<sym> = v5109;

    // 0x180fff512: mov dword ptr [rax + r11], ecx
    *(uint32_t*)0x7fff001fed90 = 0x28;

    // 0x180fff52a: cmp rcx, r8
    *(bytes<0>*)<sym> = v5291;

    // 0x180fff540: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v5327;

    // 0x180fff56f: cmp rax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fff5e9: mov qword ptr [rax + rcx], rdx
    *(uint64_t*)0x7fff001feda0 = v5510;

    // 0x180fff605: cmp rax, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fff63d: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5645;

    // 0x180fff67c: cmp rdi, r15
    *(bytes<0>*)<sym> = v5699;

    // 0x180fff6d7: cmp rcx, qword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = v5824;

    // 0x180fff704: mov word ptr [rdx + r14], cx
    *(uint8_t*)0x7fff001feda1 = t235;
    *(uint16_t*)0x7fff001feda0 = t236;

    // 0x180fff719: cmp edi, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fff731: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fff75c: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xff;
    *(uint8_t*)0x7fff001fed3e = 0xff;
    *(uint8_t*)0x7fff001fed3d = 0xff;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0xff;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint64_t*)0x7fff001fed38 = v6005;

    // 0x180fff773: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5996;

    // 0x180fff78d: cmp rdx, 0x3d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fff883: cmp rcx, qword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = v6361;

    // 0x180fff8ce: cmp r9, 0x58
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fff8d6: mov qword ptr [rdi + r8], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x80;
    *(uint8_t*)0x7fff001fed92 = 0x2e;
    *(uint8_t*)0x7fff001fed91 = 0xb0;
    *(uint64_t*)0x7fff001fed90 = v6345;

    // 0x180fff8e1: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v6489;

    // 0x180fff8ef: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v6517;

    // 0x180fff900: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v6550;

    // 0x180fff961: mov r14d, edi
    *(bytes<0>*)<sym> = t237;

    // 0x180fff964: and r14d, r11d
    *(bytes<0>*)<sym> = t238;

    // 0x180fff967: lea edx, [rdi + 0xa8]
    *(bytes<0>*)<sym> = t239;

    // 0x180fff96d: and edx, r11d
    *(bytes<0>*)<sym> = t240;

    // 0x180fff977: mov r13d, r12d
    *(bytes<0>*)<sym> = t241;

    // 0x180fff97a: and r13d, r11d
    *(bytes<0>*)<sym> = t242;

    // 0x180fff97d: cmp edx, r14d
    *(bytes<0>*)<sym> = t243;

    // 0x180fff980: adc r12d, 0
    *(bytes<0>*)<sym> = t244;

    // 0x180fff984: and r11d, r12d
    *(bytes<0>*)<sym> = t245;

    // 0x180fff995: cmp r11d, r13d
    *(bytes<0>*)<sym> = t246;

    // 0x180fff9b7: movzx edx, r14w
    *(bytes<0>*)<sym> = t247;
    *(bytes<0>*)<sym> = t248;

    // 0x180fff9df: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v6866;

    // 0x180fff9f1: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6889;

    // 0x180fffa02: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6912;

    // 0x180fffa32: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x49;
    *(uint8_t*)0x7fff001fed5e = 0x41;
    *(uint8_t*)0x7fff001fed5d = 0xcd;
    *(uint8_t*)0x7fff001fed5c = 0x75;
    *(uint8_t*)0x7fff001fed5b = 0x97;
    *(uint8_t*)0x7fff001fed5a = 0x24;
    *(uint8_t*)0x7fff001fed59 = 0x10;
    *(uint64_t*)0x7fff001fed58 = v6965;

    // 0x180fffa46: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x4b;
    *(uint8_t*)0x7fff001fedce = 0x9;
    *(uint8_t*)0x7fff001fedcd = 0x8a;
    *(uint8_t*)0x7fff001fedcc = 0xf;
    *(uint8_t*)0x7fff001fedcb = 0x6a;
    *(uint8_t*)0x7fff001fedca = 0xe0;
    *(uint8_t*)0x7fff001fedc9 = 0xa3;
    *(uint64_t*)0x7fff001fedc8 = v6985;

    // 0x180fffa54: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0xff;
    *(uint8_t*)0x7fff001fed56 = 0xff;
    *(uint8_t*)0x7fff001fed55 = 0xff;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0xff;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xff;
    *(uint64_t*)0x7fff001fed50 = v7006;

    // 0x180fffa72: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v7065;

    // 0x180fffa7c: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7084;

    // 0x180fffaf6: mov ecx, eax
    *(bytes<0>*)<sym> = t249;

    // 0x180fffb26: mov ecx, eax
    *(bytes<0>*)<sym> = t250;

    // 0x180fffb66: mov ecx, eax
    *(bytes<0>*)<sym> = t251;

    // 0x180fffba6: mov ecx, eax
    *(bytes<0>*)<sym> = t252;

    // 0x180fffc02: and r9d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t253;

    // 0x180fffc06: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t254;
    *(uint8_t*)0x7fff001fed46 = t255;
    *(uint8_t*)0x7fff001fed45 = t256;
    *(uint8_t*)0x7fff001fed44 = t257;
    *(uint8_t*)0x7fff001fed43 = t258;
    *(uint8_t*)0x7fff001fed42 = t259;
    *(uint8_t*)0x7fff001fed41 = t260;
    *(uint64_t*)0x7fff001fed40 = v7525;

    // 0x180fffc6b: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7639;

    // 0x180fffc82: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf1924289ff7d600;

    // 0x180fffc8b: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x180fffcd5: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x9a8d35ca68493afe;

    // 0x180fffcde: mov dword ptr [rbp - 0x118], ecx
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x180fffd1b: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fedaf = 0xff;
    *(uint8_t*)0x7fff001fedae = 0xff;
    *(uint8_t*)0x7fff001fedad = 0xff;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0xff;
    *(uint8_t*)0x7fff001fedaa = 0xff;
    *(uint8_t*)0x7fff001feda9 = 0xff;
    *(uint8_t*)0x7fff001feda8 = 0xff;
    *(uint8_t*)0x7fff001feda7 = 0xfe;
    *(uint8_t*)0x7fff001feda6 = 0xfe;
    *(uint8_t*)0x7fff001feda5 = 0x6b;
    *(uint8_t*)0x7fff001feda4 = 0x8a;
    *(uint8_t*)0x7fff001feda3 = 0x29;
    *(uint8_t*)0x7fff001feda2 = 0xf9;
    *(uint8_t*)0x7fff001feda1 = 0x3;
    *(uint128_t*)0x7fff001feda0 = 0xfffffffffffffffffefe6b8a29f90330;

    // 0x180fffd34: cmp r14, rax
    *(bytes<0>*)<sym> = 0xd916819ba11edde6;

    // 0x180fffd3f: mov dword ptr [rbp - 0x114], ecx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x180fffd4f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7920;

    // 0x180fffd85: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x75;
    *(uint8_t*)0x7fff001fed4e = 0xc4;
    *(uint8_t*)0x7fff001fed4d = 0xa1;
    *(uint8_t*)0x7fff001fed4c = 0xb6;
    *(uint8_t*)0x7fff001fed4b = 0x38;
    *(uint8_t*)0x7fff001fed4a = 0xcb;
    *(uint8_t*)0x7fff001fed49 = 0x78;
    *(uint64_t*)0x7fff001fed48 = v7995;

    // 0x180fffe2f: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v8053;

    // 0x180fffe36: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8220;

    // 0x180fffe56: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v8262;

    // 0x180fffea1: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v8353;

    // 0x180fffef0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8a6519def4d0c634;

    // 0x180fffef6: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v8461;

    // 0x180ffff0b: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8480;

    // 0x180ffff41: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x72;
    *(uint8_t*)0x7fff001fed6e = 0x38;
    *(uint8_t*)0x7fff001fed6d = 0xd0;
    *(uint8_t*)0x7fff001fed6c = 0x98;
    *(uint8_t*)0x7fff001fed6b = 0xce;
    *(uint8_t*)0x7fff001fed6a = 0xa0;
    *(uint8_t*)0x7fff001fed69 = 0x49;
    *(uint64_t*)0x7fff001fed68 = v8553;

    // 0x180ffff54: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v8237;

    // 0x180fffffb: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8778;

    // 0x181000010: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x41d63c4bc9465009;

    // 0x18100006a: movups xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint8_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint128_t*)0x7fff001ff050 = 0x10;

    // 0x181000084: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8c2a4b24ec1d7a32;

    // 0x18100008b: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8926;

    // 0x1810000da: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x19e237f43da4060b;

    // 0x18100015c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x5c;
    *(uint8_t*)0x7fff001fee16 = 0x61;
    *(uint8_t*)0x7fff001fee15 = 0x40;
    *(uint8_t*)0x7fff001fee14 = 0x98;
    *(uint8_t*)0x7fff001fee13 = 0xcc;
    *(uint8_t*)0x7fff001fee12 = 0x74;
    *(uint8_t*)0x7fff001fee11 = 0xb6;
    *(uint64_t*)0x7fff001fee10 = v9181;

    // 0x1810001f1: mov qword ptr [r15], r8
    *(uint8_t*)0x7fff001fee47 = 0x5c;
    *(uint8_t*)0x7fff001fee46 = 0x61;
    *(uint8_t*)0x7fff001fee45 = 0x40;
    *(uint8_t*)0x7fff001fee44 = 0x98;
    *(uint8_t*)0x7fff001fee43 = 0xcc;
    *(uint8_t*)0x7fff001fee42 = 0x74;
    *(uint8_t*)0x7fff001fee41 = 0xb6;
    *(uint64_t*)0x7fff001fee40 = v9189;

    // 0x1810001f4: mov qword ptr [r15 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t261;
    *(uint8_t*)0x7fff001feebe = t262;
    *(uint8_t*)0x7fff001feebd = t263;
    *(uint8_t*)0x7fff001feebc = t264;
    *(uint8_t*)0x7fff001feebb = t265;
    *(uint8_t*)0x7fff001feeba = t266;
    *(uint8_t*)0x7fff001feeb9 = t267;
    *(uint64_t*)0x7fff001feeb8 = v9361;

    // 0x1810002b2: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9179;

    // 0x1810002c0: mov qword ptr [r15 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v9641;

    // 0x1810002e3: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9683;

    // 0x1810003a5: mov qword ptr [r15 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t268;
    *(uint8_t*)0x7fff001feefe = t269;
    *(uint8_t*)0x7fff001feefd = t270;
    *(uint8_t*)0x7fff001feefc = t271;
    *(uint8_t*)0x7fff001feefb = t272;
    *(uint8_t*)0x7fff001feefa = t273;
    *(uint8_t*)0x7fff001feef9 = t274;
    *(uint64_t*)0x7fff001feef8 = v9726;

    // 0x1810003c5: mov qword ptr [r15 + 0x148], rdi
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v9938;

    // 0x1810003cc: mov qword ptr [r15 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v9930;

    // 0x181000428: mov qword ptr [r15 + 0x158], rdi
    *(uint64_t*)0x7fff001fef98 = v10051;

    // 0x18100042f: mov qword ptr [r15 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v10043;

    // 0x1810004b2: mov qword ptr [r15 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10174;

    // 0x181000552: mov qword ptr [r15 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v10403;

    // 0x181000589: mov qword ptr [r15 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v10472;

    // 0x181000590: mov qword ptr [r15 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v10464;

    // 0x1810005cc: mov qword ptr [r15 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v10540;

    // 0x1810005e7: mov qword ptr [r15 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10569;

    // 0x1803a1258: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x12;
    *(uint64_t*)0x7fff001fee38 = 0x1803a125d;

    // 0x1803a1265: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x12;
    *(uint64_t*)0x7fff001feff8 = 0x1803a126a;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t275;
    *(uint8_t*)0x7fff001feff6 = t276;
    *(uint8_t*)0x7fff001feff5 = t277;
    *(uint8_t*)0x7fff001feff4 = t278;
    *(uint8_t*)0x7fff001feff3 = t279;
    *(uint8_t*)0x7fff001feff2 = t280;
    *(uint8_t*)0x7fff001feff1 = t281;
    *(uint64_t*)0x7fff001feff0 = v10822;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t282;
    *(uint8_t*)0x7fff001fefee = t283;
    *(uint8_t*)0x7fff001fefed = t284;
    *(uint8_t*)0x7fff001fefec = t285;
    *(uint8_t*)0x7fff001fefeb = t286;
    *(uint8_t*)0x7fff001fefea = t287;
    *(uint8_t*)0x7fff001fefe9 = t288;
    *(uint64_t*)0x7fff001fefe8 = v10826;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v10836;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t289;
    *(uint8_t*)0x7fff001fefde = t290;
    *(uint8_t*)0x7fff001fefdd = t291;
    *(uint8_t*)0x7fff001fefdc = t292;
    *(uint8_t*)0x7fff001fefdb = t293;
    *(uint8_t*)0x7fff001fefda = t294;
    *(uint8_t*)0x7fff001fefd9 = t295;
    *(uint64_t*)0x7fff001fefd8 = v10842;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t296;
    *(uint8_t*)0x7fff001fefd6 = t297;
    *(uint8_t*)0x7fff001fefd5 = t298;
    *(uint8_t*)0x7fff001fefd4 = t299;
    *(uint8_t*)0x7fff001fefd3 = t300;
    *(uint8_t*)0x7fff001fefd2 = t301;
    *(uint8_t*)0x7fff001fefd1 = t302;
    *(uint64_t*)0x7fff001fefd0 = v10800;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t303;
    *(uint8_t*)0x7fff001fefce = t304;
    *(uint8_t*)0x7fff001fefcd = t305;
    *(uint8_t*)0x7fff001fefcc = t306;
    *(uint8_t*)0x7fff001fefcb = t307;
    *(uint8_t*)0x7fff001fefca = t308;
    *(uint8_t*)0x7fff001fefc9 = t309;
    *(uint64_t*)0x7fff001fefc8 = v10834;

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
    *(uint8_t*)0x0 = t310;
    *(uint8_t*)0x0 = t310;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t311;
    *(uint8_t*)0x0 = t311;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t312;
    *(uint8_t*)0x0 = t312;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t313;
    *(uint8_t*)0x0 = t313;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t314;
    *(uint8_t*)0x0 = t314;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t315;
    *(uint8_t*)0x0 = t315;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t316;
    *(uint8_t*)0x0 = t316;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t317;
    *(uint8_t*)0x0 = t317;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t318;
    *(uint8_t*)0x0 = t318;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t319;
    *(uint8_t*)0x0 = t319;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t320;
    *(uint8_t*)0x0 = t320;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t321;
    *(uint8_t*)0x0 = t321;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t322;
    *(uint8_t*)0x0 = t322;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t323;
    *(uint8_t*)0x0 = t323;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t324;
    *(uint8_t*)0x0 = t324;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t325;
    *(uint8_t*)0x0 = t325;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t326;
    *(uint8_t*)0x0 = t326;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t327;
    *(uint8_t*)0x0 = t327;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t328;
    *(uint8_t*)0x0 = t328;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t329;
    *(uint8_t*)0x0 = t329;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t330;
    *(uint8_t*)0x0 = t330;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t331;
    *(uint8_t*)0x0 = t331;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t332;
    *(uint8_t*)0x0 = t332;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t333;
    *(uint8_t*)0x0 = t333;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t334;
    *(uint8_t*)0x0 = t334;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t335;
    *(uint8_t*)0x0 = t335;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t336;
    *(uint8_t*)0x0 = t336;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t337;
    *(uint8_t*)0x0 = t337;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t338;
    *(uint8_t*)0x0 = t338;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t339;
    *(uint8_t*)0x0 = t339;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t340;
    *(uint8_t*)0x0 = t340;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t341;
    *(uint8_t*)0x0 = t341;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t342;
    *(uint8_t*)0x0 = t342;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t343;
    *(uint8_t*)0x0 = t343;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t344;
    *(uint8_t*)0x0 = t344;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t345;
    *(uint8_t*)0x0 = t345;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t346;
    *(uint8_t*)0x0 = t346;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t347;
    *(uint8_t*)0x0 = t347;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t348;
    *(uint8_t*)0x0 = t348;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t349;
    *(uint8_t*)0x0 = t349;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t350;
    *(uint8_t*)0x0 = t350;
```
