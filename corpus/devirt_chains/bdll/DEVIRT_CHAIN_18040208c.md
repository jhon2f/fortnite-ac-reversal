# Devirtualized pseudocode — chain bdll_18040208c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040208c` |
| seed | `0xd328d20bb5e6b409` |
| insns_emulated | `4000` |
| expected_insns | `1583` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd4dc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1520 |
| raw mem_writes | 6181 |
| stmts after lifting | 3171 |
| constant-only writes before fold | 2099 |
| constant-only writes after fold  | 2099 |
| byte-stores coalesced | 161 |
| stmts killed by DCE | 1314 |
| CSE duplicate RHS avoided | 48 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.09 |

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
    t3 = (v4053 - v4047)
    t4 = (v4072 + v4026)
    t5 = (v4047 + v4094)
    t6 = (v4113 + v4088)
    t7 = (v6146 + v4213)
    t8 = (v6153 + v6122)
    t9 = (v6161 - v6140)
   t10 = (v6177 + v6169)
   t11 = (v6189 + v6217)
   t12 = (v6207 - v6217)
   t13 = zext<?>(v6649)
   t14 = zext<?>(v6652)
   t15 = zext<?>(v6660)
   t16 = zext<?>(v6663)
   t17 = (v6671 >> 0x1b)
   t18 = zext<?>(v6680)
   t19 = zext<?>(v6683)
   t20 = zext<?>(v6699)
   t21 = zext<?>(v6708)
   t22 = (v6700 << 0x1b)
   t23 = (v6664 | v6716)
   t24 = (v6730 >> 0x36)
   t25 = concat(extract<63:16>(v6732), (extract<15:0>(v6732) + zext<?>(v6741)))
   t26 = (v6776 & v6723)
   t27 = (v6778 + v6609)
   t28 = zext<?>(v6794)
   t29 = (v6795 << 0x36)
   t30 = (v6785 + v6797)
   t31 = (v6804 - v6567)
   t32 = (v6812 - v6601)
   t33 = (v6828 - v6641)
   t34 = (v6852 + v6862)
   t35 = (v7181 ^ v7177)
   t36 = (v7183 * v7177)
   t37 = (v7194 >> 0x3c)
   t38 = (v7203 >> 0x12)
   t39 = zext<?>(v7214)
   t40 = (v7207 >> (zext<64>(extract<7:0>(v7196)) & 0x3f))
   t41 = (v7217 ^ v7190)
   t42 = (v7224 * v7177)
   t43 = (v7237 ^ v7235)
   t44 = (v7239 * v7235)
   t45 = (v7250 >> 0x3c)
   t46 = (v7259 >> 0x12)
   t47 = zext<?>(v7270)
   t48 = (v7263 >> (zext<64>(extract<7:0>(v7252)) & 0x3f))
   t49 = (v7273 ^ v7246)
   t50 = (v7280 * v7235)
   t51 = (v7287 ^ v7231)
   t52 = (v7298 ^ v7291)
   t53 = (v7309 ^ v7307)
   t54 = (v7311 * v7307)
   t55 = (v7322 >> 0x3c)
   t56 = (v7331 >> 0x12)
   t57 = zext<?>(v7342)
   t58 = (v7335 >> (zext<64>(extract<7:0>(v7324)) & 0x3f))
   t59 = (v7345 ^ v7318)
   t60 = (v7352 * v7307)
   t61 = (v7359 ^ v7231)
   t62 = (v7370 ^ v7363)
   t63 = (v7381 ^ v7379)
   t64 = (v7383 * v7379)
   t65 = (v7394 >> 0x3c)
   t66 = (v7403 >> 0x12)
   t67 = zext<?>(v7414)
   t68 = (v7407 >> (zext<64>(extract<7:0>(v7396)) & 0x3f))
   t69 = (v7372 | v7300)
   t70 = (v7417 ^ v7390)
   t71 = (v7431 * v7379)
   t72 = (v7438 ^ v7231)
   t73 = (v7449 ^ v7442)
   t74 = (v7451 | v7424)
   t75 = concat(0x0, ((v7470 == 0) ? 0x1 : 0x0))
   t76 = (v9214 - v9212)
   t77 = (v9216 + v9205)
   t78 = (v9232 - v9212)
   t79 = (v9260 + v9258)
   t80 = (v9234 - v9276)
   t81 = (v9212 + v9300)
   t82 = -(v9300)
   t83 = (v9316 + v9334)
   t84 = (v9346 - v9334)
   t85 = (v9442 - v9434)
   t86 = (v9444 + v9452)
   t87 = (v9468 - v9434)
   t88 = (v9478 + v9452)
   t89 = (v9515 - v9494)
   t90 = (v9454 - v9523)
   t91 = (v9561 + v9553)
   t92 = (v9434 + v9523)
   t93 = (v9579 - v9595)
   t94 = (v9587 + v9595)
   t95 = (v9615 + v9607)
   t96 = (v10394 + v10390)
   t97 = (v10963 * v10961)
   t98 = (v10969 >> 0x20)
   t99 = (v10978 >> 0x3c)
  t100 = (v10971 >> (zext<64>(extract<7:0>(v10980)) & 0x3f))
  t101 = (v10987 ^ v10965)
  t102 = (v10994 * v10961)
  t103 = (v11001 ^ v10959)
  t104 = (v11012 * v11005)
  t105 = -(v11014)
  t106 = (v11030 * v11005)
  t107 = -(v11032)
  t108 = (v11048 * v11005)
  t109 = -(v11050)
  t110 = (v11066 * v11005)
  t111 = -(v11068)
  t112 = (v11084 * v11005)
  t113 = (v11090 ^ v10959)
  t114 = (v11092 ^ v11086)
  t115 = (v11106 * v11005)
  t116 = (v11112 - v11108)
  t117 = extract<63:56>(v2059)
  t118 = extract<55:48>(v2059)
  t119 = extract<47:40>(v2059)
  t120 = extract<39:32>(v2059)
  t121 = extract<31:24>(v2059)
  t122 = extract<23:16>(v2059)
  t123 = extract<15:8>(v2059)
  t124 = extract<63:56>(v2050)
  t125 = extract<55:48>(v2050)
  t126 = extract<47:40>(v2050)
  t127 = extract<39:32>(v2050)
  t128 = extract<31:24>(v2050)
  t129 = extract<23:16>(v2050)
  t130 = extract<15:8>(v2050)
  t131 = extract<63:56>(v2056)
  t132 = extract<55:48>(v2056)
  t133 = extract<47:40>(v2056)
  t134 = extract<39:32>(v2056)
  t135 = extract<31:24>(v2056)
  t136 = extract<23:16>(v2056)
  t137 = extract<15:8>(v2056)
  t138 = extract<63:56>(v2048)
  t139 = extract<55:48>(v2048)
  t140 = extract<47:40>(v2048)
  t141 = extract<39:32>(v2048)
  t142 = extract<31:24>(v2048)
  t143 = extract<23:16>(v2048)
  t144 = extract<15:8>(v2048)
  t145 = extract<63:56>(v2049)
  t146 = extract<55:48>(v2049)
  t147 = extract<47:40>(v2049)
  t148 = extract<39:32>(v2049)
  t149 = extract<31:24>(v2049)
  t150 = extract<23:16>(v2049)
  t151 = extract<15:8>(v2049)
  t152 = extract<63:56>(v2055)
  t153 = extract<55:48>(v2055)
  t154 = extract<47:40>(v2055)
  t155 = extract<39:32>(v2055)
  t156 = extract<31:24>(v2055)
  t157 = extract<23:16>(v2055)
  t158 = extract<15:8>(v2055)
  t159 = extract<63:56>(v2054)
  t160 = extract<55:48>(v2054)
  t161 = extract<47:40>(v2054)
  t162 = extract<39:32>(v2054)
  t163 = extract<31:24>(v2054)
  t164 = extract<23:16>(v2054)
  t165 = extract<15:8>(v2054)
  t166 = extract<63:56>(v2051)
  t167 = extract<55:48>(v2051)
  t168 = extract<47:40>(v2051)
  t169 = extract<39:32>(v2051)
  t170 = extract<31:24>(v2051)
  t171 = extract<23:16>(v2051)
  t172 = extract<15:8>(v2051)
  t173 = extract<63:56>(v2247)
  t174 = extract<55:48>(v2247)
  t175 = extract<47:40>(v2247)
  t176 = extract<39:32>(v2247)
  t177 = extract<31:24>(v2247)
  t178 = extract<23:16>(v2247)
  t179 = extract<15:8>(v2247)
  t180 = extract<63:56>(v2058)
  t181 = extract<55:48>(v2058)
  t182 = extract<47:40>(v2058)
  t183 = extract<39:32>(v2058)
  t184 = extract<31:24>(v2058)
  t185 = extract<23:16>(v2058)
  t186 = extract<15:8>(v2058)
  t187 = extract<63:56>(v2053)
  t188 = extract<55:48>(v2053)
  t189 = extract<47:40>(v2053)
  t190 = extract<39:32>(v2053)
  t191 = extract<31:24>(v2053)
  t192 = extract<23:16>(v2053)
  t193 = extract<15:8>(v2053)
  t194 = extract<63:56>(v2057)
  t195 = extract<55:48>(v2057)
  t196 = extract<47:40>(v2057)
  t197 = extract<39:32>(v2057)
  t198 = extract<31:24>(v2057)
  t199 = extract<23:16>(v2057)
  t200 = extract<15:8>(v2057)
  t201 = extract<63:56>(v4005)
  t202 = extract<55:48>(v4005)
  t203 = extract<47:40>(v4005)
  t204 = extract<39:32>(v4005)
  t205 = extract<31:24>(v4005)
  t206 = extract<23:16>(v4005)
  t207 = extract<15:8>(v4005)
  t208 = extract<63:56>(v4028)
  t209 = extract<55:48>(v4028)
  t210 = extract<47:40>(v4028)
  t211 = extract<39:32>(v4028)
  t212 = extract<31:24>(v4028)
  t213 = extract<23:16>(v4028)
  t214 = extract<15:8>(v4028)
  t215 = extract<63:56>(v4146)
  t216 = extract<55:48>(v4146)
  t217 = extract<47:40>(v4146)
  t218 = extract<39:32>(v4146)
  t219 = extract<31:24>(v4146)
  t220 = extract<23:16>(v4146)
  t221 = extract<15:8>(v4146)
  t222 = extract<63:56>(v4161)
  t223 = extract<55:48>(v4161)
  t224 = extract<47:40>(v4161)
  t225 = extract<39:32>(v4161)
  t226 = extract<31:24>(v4161)
  t227 = extract<23:16>(v4161)
  t228 = extract<15:8>(v4161)
  t229 = extract<63:56>(v4174)
  t230 = extract<55:48>(v4174)
  t231 = extract<47:40>(v4174)
  t232 = extract<39:32>(v4174)
  t233 = extract<31:24>(v4174)
  t234 = extract<23:16>(v4174)
  t235 = extract<15:8>(v4174)
  t236 = extract<63:56>(v4187)
  t237 = extract<55:48>(v4187)
  t238 = extract<47:40>(v4187)
  t239 = extract<39:32>(v4187)
  t240 = extract<31:24>(v4187)
  t241 = extract<23:16>(v4187)
  t242 = extract<15:8>(v4187)
  t243 = extract<63:56>(v4213)
  t244 = extract<55:48>(v4213)
  t245 = extract<47:40>(v4213)
  t246 = extract<39:32>(v4213)
  t247 = extract<31:24>(v4213)
  t248 = extract<23:16>(v4213)
  t249 = extract<15:8>(v4213)
  t250 = extract<63:56>(v4226)
  t251 = extract<55:48>(v4226)
  t252 = extract<47:40>(v4226)
  t253 = extract<39:32>(v4226)
  t254 = extract<31:24>(v4226)
  t255 = extract<23:16>(v4226)
  t256 = extract<15:8>(v4226)
  t257 = extract<63:56>(v4121)
  t258 = extract<55:48>(v4121)
  t259 = extract<47:40>(v4121)
  t260 = extract<39:32>(v4121)
  t261 = extract<31:24>(v4121)
  t262 = extract<23:16>(v4121)
  t263 = extract<15:8>(v4121)
  t264 = extract<15:8>(v5886)
  t265 = extract<15:0>(v5886)
  t266 = extract<31:0>(v6647)
  t267 = (v6649 & 0x7ffffff)
  t268 = extract<31:0>((0xa8 + v6647))
  t269 = (v6660 & 0x7ffffff)
  t270 = extract<31:0>(v6673)
  t271 = (v6680 & 0x7ffffff)
  t272 = (v6663 - v6652)
  t273 = (extract<31:0>(v6673) + zext<?>(v6693))
  t274 = (0x7ffffff & v6699)
  t275 = (v6708 - v6683)
  t276 = (extract<15:0>(v6732) + zext<?>(v6741))
  t277 = zext<?>(v6793)
  t278 = extract<63:56>(v6866)
  t279 = extract<55:48>(v6866)
  t280 = extract<47:40>(v6866)
  t281 = extract<39:32>(v6866)
  t282 = extract<31:24>(v6866)
  t283 = extract<23:16>(v6866)
  t284 = extract<15:8>(v6866)
  t285 = extract<31:0>(v7196)
  t286 = extract<31:0>(v7252)
  t287 = extract<31:0>(v7324)
  t288 = extract<31:0>(v7396)
  t289 = extract<63:56>(v9360)
  t290 = extract<55:48>(v9360)
  t291 = extract<47:40>(v9360)
  t292 = extract<39:32>(v9360)
  t293 = extract<31:24>(v9360)
  t294 = extract<23:16>(v9360)
  t295 = extract<15:8>(v9360)
  t296 = extract<63:56>(v9640)
  t297 = extract<55:48>(v9640)
  t298 = extract<47:40>(v9640)
  t299 = extract<39:32>(v9640)
  t300 = extract<31:24>(v9640)
  t301 = extract<23:16>(v9640)
  t302 = extract<15:8>(v9640)
  t303 = extract<63:56>(v9725)
  t304 = extract<55:48>(v9725)
  t305 = extract<47:40>(v9725)
  t306 = extract<39:32>(v9725)
  t307 = extract<31:24>(v9725)
  t308 = extract<23:16>(v9725)
  t309 = extract<15:8>(v9725)
  t310 = extract<63:56>(v10402)
  t311 = extract<55:48>(v10402)
  t312 = extract<47:40>(v10402)
  t313 = extract<39:32>(v10402)
  t314 = extract<31:24>(v10402)
  t315 = extract<23:16>(v10402)
  t316 = extract<15:8>(v10402)
  t317 = extract<63:56>(v10821)
  t318 = extract<55:48>(v10821)
  t319 = extract<47:40>(v10821)
  t320 = extract<39:32>(v10821)
  t321 = extract<31:24>(v10821)
  t322 = extract<23:16>(v10821)
  t323 = extract<15:8>(v10821)
  t324 = extract<63:56>(v10825)
  t325 = extract<55:48>(v10825)
  t326 = extract<47:40>(v10825)
  t327 = extract<39:32>(v10825)
  t328 = extract<31:24>(v10825)
  t329 = extract<23:16>(v10825)
  t330 = extract<15:8>(v10825)
  t331 = extract<63:56>(v10841)
  t332 = extract<55:48>(v10841)
  t333 = extract<47:40>(v10841)
  t334 = extract<39:32>(v10841)
  t335 = extract<31:24>(v10841)
  t336 = extract<23:16>(v10841)
  t337 = extract<15:8>(v10841)
  t338 = extract<63:56>(v10799)
  t339 = extract<55:48>(v10799)
  t340 = extract<47:40>(v10799)
  t341 = extract<39:32>(v10799)
  t342 = extract<31:24>(v10799)
  t343 = extract<23:16>(v10799)
  t344 = extract<15:8>(v10799)
  t345 = extract<63:56>(v10833)
  t346 = extract<55:48>(v10833)
  t347 = extract<47:40>(v10833)
  t348 = extract<39:32>(v10833)
  t349 = extract<31:24>(v10833)
  t350 = extract<23:16>(v10833)
  t351 = extract<15:8>(v10833)
  t352 = extract<7:0>(v11108)
  t353 = (0x2 * extract<7:0>(v11108))
  t354 = (0x3 * extract<7:0>(v11108))
  t355 = (0x4 * extract<7:0>(v11108))
  t356 = (0x5 * extract<7:0>(v11108))
  t357 = (0x6 * extract<7:0>(v11108))
  t358 = (0x7 * extract<7:0>(v11108))
  t359 = (0x8 * extract<7:0>(v11108))
  t360 = (0x9 * extract<7:0>(v11108))
  t361 = (0xa * extract<7:0>(v11108))
  t362 = (0xb * extract<7:0>(v11108))
  t363 = (0xc * extract<7:0>(v11108))
  t364 = (0xd * extract<7:0>(v11108))
  t365 = (0xe * extract<7:0>(v11108))
  t366 = (0xf * extract<7:0>(v11108))
  t367 = (0x10 * extract<7:0>(v11108))
  t368 = (0x11 * extract<7:0>(v11108))
  t369 = (0x12 * extract<7:0>(v11108))
  t370 = (0x13 * extract<7:0>(v11108))
  t371 = (0x14 * extract<7:0>(v11108))
  t372 = (0x15 * extract<7:0>(v11108))
  t373 = (0x16 * extract<7:0>(v11108))
  t374 = (0x17 * extract<7:0>(v11108))
  t375 = (0x18 * extract<7:0>(v11108))
  t376 = (0x19 * extract<7:0>(v11108))
  t377 = (0x1a * extract<7:0>(v11108))
  t378 = (0x1b * extract<7:0>(v11108))
  t379 = (0x1c * extract<7:0>(v11108))
  t380 = (0x1d * extract<7:0>(v11108))
  t381 = (0x1e * extract<7:0>(v11108))
  t382 = (0x1f * extract<7:0>(v11108))
  t383 = (0x20 * extract<7:0>(v11108))
  t384 = (0x21 * extract<7:0>(v11108))
  t385 = (0x22 * extract<7:0>(v11108))
  t386 = (0x23 * extract<7:0>(v11108))
  t387 = (0x24 * extract<7:0>(v11108))
  t388 = (0x25 * extract<7:0>(v11108))
  t389 = (0x26 * extract<7:0>(v11108))
  t390 = (0x27 * extract<7:0>(v11108))
  t391 = (0x28 * extract<7:0>(v11108))
  t392 = (0x29 * extract<7:0>(v11108))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180057edd: mov rax, qword ptr [r12]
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

    // 0x180ffeed1: mov r8, rbx
    r8 = v2792;

    // 0x180ffeed4: xor r8, rdi
    r8 = v3221;

    // 0x180ffeedb: mov rax, r8
    rax = v3232;

    // 0x180ffeee2: mov r9, r8
    r9 = v3232;

    // 0x180ffef23: add r14, rdx
    r14 = v2967;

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
    r8 = v3802;

    // 0x180fff0c0: mov r12, qword ptr [rbp - 0x38]
    r12 = v3368;

    // 0x180fff0f0: mov rdx, r10
    rdx = v3383;

    // 0x180fff0f6: sub rdx, r8
    rdx = v3892;

    // 0x180fff0f9: imul rdx, rbx
    rdx = v3900;

    // 0x180fff0fd: lea rax, [r14 + r8]
    rax = v3329;

    // 0x180fff128: mov r11, rsi
    r11 = v3953;

    // 0x180fff139: sub rcx, r8
    rcx = v3970;

    // 0x180fff14c: mov r14, qword ptr [rbp - 0x128]
    r14 = v2673;

    // 0x180fff153: mov rdx, qword ptr [r14 + 0x178]
    rdx = v2057;

    // 0x180fff161: sub rdx, r9
    rdx = t1;

    // 0x180fff16e: add rdx, rsi
    rdx = t2;

    // 0x180fff178: imul rdx, r12
    rdx = v4028;

    // 0x180fff17c: mov r8, r10
    r8 = v3383;

    // 0x180fff189: sub r8, rdx
    r8 = t3;

    // 0x180fff18c: add r8, rsi
    r8 = t4;

    // 0x180fff18f: imul r8, rbx
    r8 = v4080;

    // 0x180fff1a7: add rdx, rsi
    rdx = t5;

    // 0x180fff1aa: add rdx, r8
    rdx = t6;

    // 0x180fff1ad: imul rcx, r11
    rcx = v3986;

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

    // 0x180fff289: sub rcx, rdx
    rcx = v4344;

    // 0x180fff28c: add rdx, r10
    rdx = v3383;

    // 0x180fff29d: mov rsi, r10
    rsi = v3383;

    // 0x180fff2aa: mov r14, r10
    r14 = v3383;

    // 0x180fff2c2: sub rdi, rdx
    rdi = v4399;

    // 0x180fff2c5: add rdi, rax
    rdi = v4431;

    // 0x180fff2cf: sub rax, rdx
    rax = v4447;

    // 0x180fff2d2: add rdx, rcx
    rdx = v4364;

    // 0x180fff2d5: sub rdi, rcx
    rdi = v4439;

    // 0x180fff2d8: sub rax, rcx
    rax = v4449;

    // 0x180fff2df: imul rdi, rbx
    rdi = v4465;

    // 0x180fff2e3: add rdx, rdi
    rdx = v4492;

    // 0x180fff317: imul r8, r12
    r8 = v4551;

    // 0x180fff31b: mov r15, r10
    r15 = v3383;

    // 0x180fff31e: mov rcx, r10
    rcx = v3383;

    // 0x180fff321: mov rsi, r9
    rsi = v4159;

    // 0x180fff358: imul r9, rbx
    r9 = v4617;

    // 0x180fff35f: imul rax, qword ptr [rbp - 0x60]
    rax = v4504;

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

    // 0x180fff3c2: add r13, rdi
    r13 = v4757;

    // 0x180fff3e1: mov r9, qword ptr [rbp - 0x10]
    r9 = v3418;

    // 0x180fff3f1: or r9, rdi
    r9 = v4805;

    // 0x180fff3f4: mov rax, r8
    rax = v4764;

    // 0x180fff402: add r9, rax
    r9 = v4865;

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

    // 0x180fff434: imul rcx, r12
    rcx = v4909;

    // 0x180fff455: or rdx, rdi
    rdx = v4981;

    // 0x180fff476: or rdx, rdi
    rdx = v5056;

    // 0x180fff479: mov rsi, r8
    rsi = v4764;

    // 0x180fff47c: mov r11, r8
    r11 = v4764;

    // 0x180fff486: add r11, rdx
    r11 = v5063;

    // 0x180fff4a1: mov r8, qword ptr [rbp - 0x40]
    r8 = v3387;

    // 0x180fff4a8: mov r9, qword ptr [rbp - 0x10]
    r9 = v3418;

    // 0x180fff4ba: or rdi, rdx
    rdi = v5109;

    // 0x180fff4c0: mov r13, qword ptr [rbp - 0x68]
    r13 = v3795;

    // 0x180fff4cb: add rdi, rsi
    rdi = v5166;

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

    // 0x180fff50e: imul rax, r12
    rax = v5212;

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

    // 0x180fff55e: imul rdx, rsi
    rdx = v5371;

    // 0x180fff580: add rax, rcx
    rax = v5417;

    // 0x180fff586: mov r10, r12
    r10 = v4963;

    // 0x180fff58d: add rax, rdx
    rax = v5379;

    // 0x180fff59a: mov r12, qword ptr [rbp - 0x50]
    r12 = v2998;

    // 0x180fff5a1: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4580;

    // 0x180fff5c9: imul rdi, r10
    rdi = v5478;

    // 0x180fff5cd: mov r9, r10
    r9 = v5441;

    // 0x180fff5e1: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3953;

    // 0x180fff5e5: imul rax, rsi
    rax = v5528;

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
    rcx = v5536;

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

    // 0x180fff79b: or rdi, rdx
    rdi = v6059;

    // 0x180fff79e: mov rdx, r9
    rdx = v6026;

    // 0x180fff7a8: add rdx, rdi
    rdx = v6091;

    // 0x180fff7ab: mov rdi, r8
    rdi = v6013;

    // 0x180fff7ae: sub rdi, rcx
    rdi = v6120;

    // 0x180fff7b4: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3368;

    // 0x180fff7b8: imul rdx, rsi
    rdx = v6130;

    // 0x180fff7c9: add r8, qword ptr [rbp - 0x120]
    r8 = t7;

    // 0x180fff7d0: add r8, rdi
    r8 = t8;

    // 0x180fff7d3: sub r8, rdx
    r8 = t9;

    // 0x180fff7e0: add r9, r8
    r9 = t10;

    // 0x180fff7e3: lea r8, [rcx + r10]
    r8 = v6038;

    // 0x180fff7f7: mov r13, qword ptr [rbp - 0x78]
    r13 = v3888;

    // 0x180fff7fb: imul r9, r13
    r9 = v6179;

    // 0x180fff7ff: add r8, r9
    r8 = t11;

    // 0x180fff802: sub rdi, r9
    rdi = t12;

    // 0x180fff81f: mov r11, qword ptr [rbp - 0x110]
    r11 = v4159;

    // 0x180fff839: imul r9, rsi
    r9 = v6275;

    // 0x180fff83d: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4580;

    // 0x180fff867: imul r10, r13
    r10 = v6307;

    // 0x180fff86e: imul rdi, rax
    rdi = v6229;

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

    // 0x180fff92e: imul rax, qword ptr [rbp - 0x38]
    rax = v6593;

    // 0x180fff93d: mov r15, qword ptr [rbp - 0xe0]
    r15 = v4200;

    // 0x180fff950: imul rbx, r13
    rbx = v6633;

    // 0x180fff95a: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4187;

    // 0x180fff961: mov r14d, edi
    r14 = t13;

    // 0x180fff964: and r14d, r11d
    r14 = t14;

    // 0x180fff967: lea edx, [rdi + 0xa8]
    rdx = t15;

    // 0x180fff96d: and edx, r11d
    rdx = t16;

    // 0x180fff970: mov r12, rdi
    r12 = v6647;

    // 0x180fff973: shr r12, 0x1b
    r12 = t17;

    // 0x180fff977: mov r13d, r12d
    r13 = t18;

    // 0x180fff97a: and r13d, r11d
    r13 = t19;

    // 0x180fff980: adc r12d, 0
    r12 = t20;

    // 0x180fff984: and r11d, r12d
    r11 = t21;

    // 0x180fff987: shl r12, 0x1b
    r12 = t22;

    // 0x180fff98b: or rdx, r12
    rdx = t23;

    // 0x180fff98e: mov r14, rdi
    r14 = v6647;

    // 0x180fff991: shr r14, 0x36
    r14 = t24;

    // 0x180fff998: lea rcx, [rcx + rsi]
    rcx = v6395;

    // 0x180fff99c: adc r14w, 0
    r14 = t25;

    // 0x180fff9b1: and rcx, rdx
    rcx = t26;

    // 0x180fff9b4: add rcx, r8
    rcx = t27;

    // 0x180fff9b7: movzx edx, r14w
    rdx = t28;

    // 0x180fff9bb: shl rdx, 0x36
    rdx = t29;

    // 0x180fff9bf: add rcx, rdx
    rcx = t30;

    // 0x180fff9c2: sub rcx, r9
    rcx = t31;

    // 0x180fff9c8: sub rcx, rax
    rcx = t32;

    // 0x180fff9ce: sub rcx, rbx
    rcx = t33;

    // 0x180fff9d4: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3953;

    // 0x180fff9d8: imul rcx, rbx
    rcx = v6844;

    // 0x180fff9dc: add r9, rcx
    r9 = t34;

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

    // 0x180fffa61: sub r8, rcx
    r8 = v7025;

    // 0x180fffa64: sbb r10, rax
    r10 = v7033;

    // 0x180fffa67: imul r10, rbx
    r10 = v7049;

    // 0x180fffa6b: imul r8, rbx
    r8 = v7041;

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
    r10 = t35;

    // 0x180fffae2: imul r10, r8
    r10 = t36;

    // 0x180fffae6: mov rax, r10
    rax = v7190;

    // 0x180fffae9: shr rax, 0x3c
    rax = t37;

    // 0x180fffaed: mov rdx, r10
    rdx = v7190;

    // 0x180fffaf3: shr rdx, cl
    rdx = t38;

    // 0x180fffaf6: mov ecx, eax
    rcx = t39;

    // 0x180fffaf8: shr rdx, cl
    rdx = t40;

    // 0x180fffafb: xor rdx, r10
    rdx = t41;

    // 0x180fffafe: imul rdx, r8
    rdx = t42;

    // 0x180fffb0c: mov r10, r9
    r10 = v7179;

    // 0x180fffb0f: xor r10, r8
    r10 = t43;

    // 0x180fffb12: imul r10, r8
    r10 = t44;

    // 0x180fffb16: mov rax, r10
    rax = v7246;

    // 0x180fffb19: shr rax, 0x3c
    rax = t45;

    // 0x180fffb1d: mov r11, r10
    r11 = v7246;

    // 0x180fffb23: shr r11, cl
    r11 = t46;

    // 0x180fffb26: mov ecx, eax
    rcx = t47;

    // 0x180fffb28: shr r11, cl
    r11 = t48;

    // 0x180fffb2b: xor r11, r10
    r11 = t49;

    // 0x180fffb2e: imul r11, r8
    r11 = t50;

    // 0x180fffb32: xor r11, rdx
    r11 = t51;

    // 0x180fffb3f: xor r8, r11
    r8 = t52;

    // 0x180fffb4c: mov r11, r9
    r11 = v7179;

    // 0x180fffb4f: xor r11, r10
    r11 = t53;

    // 0x180fffb52: imul r11, r10
    r11 = t54;

    // 0x180fffb56: mov rax, r11
    rax = v7318;

    // 0x180fffb59: shr rax, 0x3c
    rax = t55;

    // 0x180fffb5d: mov rbx, r11
    rbx = v7318;

    // 0x180fffb63: shr rbx, cl
    rbx = t56;

    // 0x180fffb66: mov ecx, eax
    rcx = t57;

    // 0x180fffb68: shr rbx, cl
    rbx = t58;

    // 0x180fffb6b: xor rbx, r11
    rbx = t59;

    // 0x180fffb6e: imul rbx, r10
    rbx = t60;

    // 0x180fffb72: xor rbx, rdx
    rbx = t61;

    // 0x180fffb7f: xor r10, rbx
    r10 = t62;

    // 0x180fffb8c: mov rbx, r9
    rbx = v7179;

    // 0x180fffb8f: xor rbx, r11
    rbx = t63;

    // 0x180fffb92: imul rbx, r11
    rbx = t64;

    // 0x180fffb96: mov rax, rbx
    rax = v7390;

    // 0x180fffb99: shr rax, 0x3c
    rax = t65;

    // 0x180fffb9d: mov r14, rbx
    r14 = v7390;

    // 0x180fffba3: shr r14, cl
    r14 = t66;

    // 0x180fffba6: mov ecx, eax
    rcx = t67;

    // 0x180fffba8: shr r14, cl
    r14 = t68;

    // 0x180fffbab: or r10, r8
    r10 = t69;

    // 0x180fffbae: xor r14, rbx
    r14 = t70;

    // 0x180fffbb1: imul r14, r11
    r14 = t71;

    // 0x180fffbb5: xor r14, rdx
    r14 = t72;

    // 0x180fffbc2: xor rax, r14
    rax = t73;

    // 0x180fffbc7: or rax, r10
    rax = t74;

    // 0x180fffbca: setne cl
    rcx = t75;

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

    // 0x180fffc17: mov r14, r10
    r14 = v7478;

    // 0x180fffc1a: mov r13, r10
    r13 = v7478;

    // 0x180fffc1d: xor r14, rbx
    r14 = v7542;

    // 0x180fffc24: mov rax, r14
    rax = v7555;

    // 0x180fffc2b: mov r10, r14
    r10 = v7555;

    // 0x180fffc54: sub r8, rsi
    r8 = v7614;

    // 0x180fffc61: mov r15, r12
    r15 = v6963;

    // 0x180fffc64: mov r12, qword ptr [rbp - 0x38]
    r12 = v3368;

    // 0x180fffc6f: imul r8, rax
    r8 = v7624;

    // 0x180fffc9b: mov r11, r13
    r11 = v7546;

    // 0x180fffc9e: xor r11, rdx
    r11 = v7695;

    // 0x180fffca5: mov rax, r11
    rax = v7706;

    // 0x180fffcac: mov rbx, r11
    rbx = v7706;

    // 0x180fffcee: mov rbx, r13
    rbx = v7546;

    // 0x180fffcf1: xor rbx, r11
    rbx = v7794;

    // 0x180fffcf8: mov rax, rbx
    rax = v7805;

    // 0x180fffcff: mov r14, rbx
    r14 = v7805;

    // 0x180fffd0c: mov rax, qword ptr [rbp - 0x10]
    rax = v6489;

    // 0x180fffd10: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6517;

    // 0x180fffd14: add rax, rcx
    rax = v7838;

    // 0x180fffd17: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6550;

    // 0x180fffd4c: mov r11, rax
    r11 = v7919;

    // 0x180fffd5d: mov r9, r13
    r9 = v7546;

    // 0x180fffd60: xor r9, rdx
    r9 = v7939;

    // 0x180fffd67: mov rax, r9
    rax = v7950;

    // 0x180fffd6e: mov rbx, r9
    rbx = v7950;

    // 0x180fffd78: shr rbx, cl
    rbx = v7967;

    // 0x180fffd8c: add r8, rsi
    r8 = v7656;

    // 0x180fffd8f: mov rax, rbx
    rax = v7994;

    // 0x180fffda6: add rcx, r8
    rcx = v8012;

    // 0x180fffda9: mov r11, rcx
    r11 = v8044;

    // 0x180fffdb6: mov r8, r13
    r8 = v7546;

    // 0x180fffdb9: xor r8, rsi
    r8 = v8054;

    // 0x180fffdc0: mov rdx, r8
    rdx = v8065;

    // 0x180fffdc7: mov rdi, r15
    rdi = v7634;

    // 0x180fffdd0: mov r9, r8
    r9 = v8065;

    // 0x180fffdee: mov r8, r13
    r8 = v7546;

    // 0x180fffdf1: xor r8, rsi
    r8 = v8128;

    // 0x180fffdf8: mov rdx, r8
    rdx = v8139;

    // 0x180fffdff: mov r10, r8
    r10 = v8139;

    // 0x180fffe15: mov rbx, r15
    rbx = v7634;

    // 0x180fffe18: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3888;

    // 0x180fffe2c: mov r15, r11
    r15 = v8052;

    // 0x180fffe3a: imul rdx, rcx
    rdx = v8198;

    // 0x180fffe3e: mov r14, rdx
    r14 = v8232;

    // 0x180fffe67: mov r10, r13
    r10 = v7546;

    // 0x180fffe6a: xor r10, r8
    r10 = v8274;

    // 0x180fffe71: mov rdx, r10
    rdx = v8285;

    // 0x180fffe78: mov r11, r10
    r11 = v8285;

    // 0x180fffeb9: mov r10, r13
    r10 = v7546;

    // 0x180fffebc: xor r10, rsi
    r10 = v8374;

    // 0x180fffec3: mov rdx, r10
    rdx = v8385;

    // 0x180fffeca: mov r11, r10
    r11 = v8385;

    // 0x180ffff19: mov r10, r13
    r10 = v7546;

    // 0x180ffff1c: xor r10, r8
    r10 = v8497;

    // 0x180ffff23: mov rdx, r10
    rdx = v8508;

    // 0x180ffff2a: mov rsi, r10
    rsi = v8508;

    // 0x180ffff34: shr rsi, cl
    rsi = v8525;

    // 0x180ffff48: mov r8, rsi
    r8 = v8552;

    // 0x180ffff51: mov rdi, r14
    rdi = v8236;

    // 0x180ffff65: mov r9, r13
    r9 = v7546;

    // 0x180ffff68: xor r13, r15
    r13 = v8601;

    // 0x180ffff6f: mov rdx, r13
    rdx = v8612;

    // 0x180ffff76: mov r12, rbx
    r12 = v8185;

    // 0x180ffff80: mov r11, r13
    r11 = v8612;

    // 0x180ffffa4: mov rdx, r9
    rdx = v8603;

    // 0x180ffffa7: mov r14, r9
    r14 = v8603;

    // 0x180ffffaa: xor rdx, rsi
    rdx = v8674;

    // 0x180ffffb1: mov r10, rdx
    r10 = v8687;

    // 0x180ffffb8: mov r8, rdx
    r8 = v8687;

    // 0x180ffffdc: mov r15, qword ptr [rbp - 0x60]
    r15 = v3953;

    // 0x180ffffe3: lea r13, [rdi + rbx]
    r13 = v8588;

    // 0x180ffffff: imul r10, rcx
    r10 = v8769;

    // 0x18100003b: mov rdi, r9
    rdi = v8603;

    // 0x18100003e: xor rdi, rsi
    rdi = v8823;

    // 0x181000045: mov rdx, rdi
    rdx = v8834;

    // 0x18100004c: mov r11, rdi
    r11 = v8834;

    // 0x181000063: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6866;

    // 0x18100009c: mov r11, r14
    r11 = v8678;

    // 0x18100009f: xor r11, r9
    r11 = v8938;

    // 0x1810000a6: mov rdx, r11
    rdx = v8949;

    // 0x1810000ad: mov rdi, r11
    rdi = v8949;

    // 0x1810000eb: mov rdi, r14
    rdi = v8678;

    // 0x1810000ee: xor rdi, r9
    rdi = v9035;

    // 0x1810000f5: mov rsi, rdi
    rsi = v9046;

    // 0x1810000fc: mov rdx, rdi
    rdx = v9046;

    // 0x18100011e: sub rdx, rbx
    rdx = v9105;

    // 0x181000153: mov r11, rdx
    r11 = v9167;

    // 0x181000156: add rcx, rax
    rcx = v9157;

    // 0x181000159: mov r8, rcx
    r8 = v9180;

    // 0x18100016a: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2998;

    // 0x181000171: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4226;

    // 0x181000178: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4213;

    // 0x18100017f: sub rcx, rsi
    rcx = t76;

    // 0x181000182: add rcx, rax
    rcx = t77;

    // 0x181000185: mov rdx, qword ptr [rbp - 0x160]
    rdx = v4161;

    // 0x18100018c: sub rdx, rsi
    rdx = t78;

    // 0x18100018f: mov r9, qword ptr [rbp - 0x18]
    r9 = v7919;

    // 0x181000193: mov rax, r9
    rax = v9242;

    // 0x18100019a: sub rcx, rax
    rcx = v9224;

    // 0x18100019d: mov rdi, rcx
    rdi = v9250;

    // 0x1810001aa: add rcx, rdi
    rcx = t79;

    // 0x1810001ad: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8219;

    // 0x1810001b1: imul rcx, rdi
    rcx = v9262;

    // 0x1810001b5: add rcx, rax
    rcx = v9272;

    // 0x1810001b8: sub rdx, rcx
    rdx = t80;

    // 0x1810001bb: mov rax, rdx
    rax = v9284;

    // 0x1810001be: mov r13, qword ptr [rbp - 0x10]
    r13 = v8479;

    // 0x1810001c6: add rcx, rax
    rcx = v9276;

    // 0x1810001c9: sub rdx, rax
    rdx = v9284;

    // 0x1810001cc: add rsi, rcx
    rsi = t81;

    // 0x1810001cf: neg rcx
    rcx = t82;

    // 0x1810001d2: mov r10, qword ptr [rbp - 0x28]
    r10 = v8777;

    // 0x1810001d6: imul rcx, r10
    rcx = v9324;

    // 0x1810001da: add rsi, rcx
    rsi = t83;

    // 0x1810001dd: mov rax, rdx
    rax = v9308;

    // 0x1810001e0: sub rax, rcx
    rax = t84;

    // 0x1810001e7: add rax, rsi
    rax = v9338;

    // 0x1810001ea: mov r15, qword ptr [rbp - 0x128]
    r15 = v2673;

    // 0x181000222: mov r14, qword ptr [rbp - 0x40]
    r14 = v7638;

    // 0x181000226: imul rax, r14
    rax = v9420;

    // 0x18100022d: mov r8, qword ptr [rbp - 0x168]
    r8 = v4174;

    // 0x181000234: sub r8, rax
    r8 = t85;

    // 0x181000241: add r8, rcx
    r8 = t86;

    // 0x181000244: mov rdx, r9
    rdx = v9242;

    // 0x18100024b: mov rsi, qword ptr [rbp - 0x170]
    rsi = v4146;

    // 0x181000252: sub rsi, rax
    rsi = t87;

    // 0x181000255: sub rsi, rdx
    rsi = v9470;

    // 0x181000258: add rsi, rcx
    rsi = t88;

    // 0x18100025b: imul rsi, rdi
    rsi = v9486;

    // 0x18100026f: sub rcx, rdx
    rcx = v9507;

    // 0x181000272: add rdx, rsi
    rdx = v9494;

    // 0x181000275: sub rcx, rsi
    rcx = t89;

    // 0x181000278: sub r8, rdx
    r8 = t90;

    // 0x18100027b: mov rsi, r8
    rsi = v9539;

    // 0x181000282: sub rcx, rsi
    rcx = v9531;

    // 0x18100028f: add rdi, rcx
    rdi = t91;

    // 0x181000292: add rax, rdx
    rax = t92;

    // 0x181000295: sub r8, rsi
    r8 = v9539;

    // 0x181000298: add rax, rsi
    rax = v9571;

    // 0x18100029b: imul rdi, r10
    rdi = v9563;

    // 0x18100029f: sub r8, rdi
    r8 = t93;

    // 0x1810002a2: add rax, rdi
    rax = t94;

    // 0x1810002af: add rcx, rax
    rcx = t95;

    // 0x1810002bd: add rcx, r8
    rcx = v9617;

    // 0x1810002c7: mov rcx, qword ptr [rbp - 0x140]
    rcx = v8460;

    // 0x1810002ce: or rcx, qword ptr [rbp - 0x70]
    rcx = v9659;

    // 0x1810002d9: or rcx, qword ptr [rbp - 0x150]
    rcx = v9668;

    // 0x1810002e0: or r11, r10
    r11 = v9332;

    // 0x1810002ea: mov rax, rcx
    rax = v9700;

    // 0x1810002f7: imul rcx, rax
    rcx = v9709;

    // 0x181000308: imul rax, qword ptr [rbp - 0x108]
    rax = v4187;

    // 0x181000310: mov r8, qword ptr [rbp - 0xd0]
    r8 = v6912;

    // 0x18100031b: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6889;

    // 0x181000323: mov r10, rbx
    r10 = v9737;

    // 0x181000326: mov r13, qword ptr [rbp - 0x58]
    r13 = v5996;

    // 0x18100032a: add r10, r13
    r10 = v9743;

    // 0x18100032d: mov r9, r8
    r9 = v9731;

    // 0x181000330: mov r14, qword ptr [rbp - 0x100]
    r14 = v4563;

    // 0x18100035d: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3888;

    // 0x181000361: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3953;

    // 0x18100036f: mov r12, qword ptr [rbp - 0xb0]
    r12 = v8925;

    // 0x181000382: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2998;

    // 0x181000388: mov r11, qword ptr [rbp - 0x10]
    r11 = v8479;

    // 0x181000391: mov rdx, qword ptr [rbp - 0x178]
    rdx = v4252;

    // 0x18100039b: mov rdi, qword ptr [rbp - 0x180]
    rdi = v4239;

    // 0x1810003ac: sub rdx, rbx
    rdx = v9866;

    // 0x1810003af: sbb rdi, r8
    rdi = v9876;

    // 0x1810003b2: mov rax, rsi
    rax = v9857;

    // 0x1810003b5: mul rdx
    rax = v9895;

    // 0x1810003b8: imul rdi, rsi
    rdi = v9903;

    // 0x1810003bc: or rdi, rdx
    rdi = v9918;

    // 0x1810003d3: mov r9, qword ptr [rbp - 0x188]
    r9 = v4278;

    // 0x1810003eb: mov rdi, qword ptr [rbp - 0x190]
    rdi = v4265;

    // 0x181000412: or rax, r12
    rax = v9821;

    // 0x18100041d: add rax, qword ptr [rbp - 0x68]
    rax = v6985;

    // 0x181000436: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v6005;

    // 0x18100043d: sub rdi, rbx
    rdi = v10080;

    // 0x181000440: mov rax, qword ptr [rbp - 0x18]
    rax = v7919;

    // 0x181000444: mov r8, qword ptr [rbp - 0x30]
    r8 = v8219;

    // 0x181000448: or rax, r8
    rax = v10092;

    // 0x181000459: add rdx, rdi
    rdx = v10082;

    // 0x18100045c: add rdi, r14
    rdi = v10082;

    // 0x18100045f: mov r12, r14
    r12 = v9755;

    // 0x181000462: imul rax, rdi
    rax = v10115;

    // 0x181000474: add rcx, rdx
    rcx = v10147;

    // 0x181000477: sub rdi, rdx
    rdi = v10139;

    // 0x18100047a: mov r11, qword ptr [rbp - 0x70]
    r11 = v9682;

    // 0x181000482: add rdi, rcx
    rdi = v10151;

    // 0x18100048f: mov r9, r14
    r9 = v9755;

    // 0x181000492: xor r9, rdx
    r9 = v10181;

    // 0x181000499: mov rax, r9
    rax = v10192;

    // 0x1810004a0: mov r10, r9
    r10 = v10192;

    // 0x1810004c3: mov rbx, r14
    rbx = v9755;

    // 0x1810004c6: xor rbx, rdi
    rbx = v10238;

    // 0x1810004cd: mov rax, rbx
    rax = v10249;

    // 0x1810004d4: mov r14, rbx
    r14 = v10249;

    // 0x18100051c: mov r9, qword ptr [rbp - 0x40]
    r9 = v7638;

    // 0x181000520: mov rax, r9
    rax = v10342;

    // 0x181000526: mov r10, r8
    r10 = v10092;

    // 0x181000529: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8479;

    // 0x18100052d: or rax, rdi
    rax = v10346;

    // 0x181000533: mov r8, qword ptr [rbp - 0x18]
    r8 = v7919;

    // 0x181000537: or rax, r8
    rax = v10364;

    // 0x18100053a: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v4028;

    // 0x181000541: sub rdx, rcx
    rdx = v10380;

    // 0x181000544: imul rdx, rax
    rdx = v10382;

    // 0x181000548: add rcx, qword ptr [rbp - 0x1b0]
    rcx = v4094;

    // 0x18100054f: add rcx, rdx
    rcx = t96;

    // 0x181000559: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v4304;

    // 0x181000560: sub rdx, r12
    rdx = v10421;

    // 0x181000563: mov rax, qword ptr [rbp - 0x1a8]
    rax = v4291;

    // 0x18100056f: sbb rax, rcx
    rax = v10431;

    // 0x181000576: mov rcx, rax
    rcx = v10443;

    // 0x181000579: mov rax, rsi
    rax = v9857;

    // 0x18100057f: or rdx, rcx
    rdx = v10447;

    // 0x181000582: add rax, r12
    rax = v10123;

    // 0x181000597: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4133;

    // 0x18100059e: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7994;

    // 0x1810005b5: mov rsi, rcx
    rsi = v10505;

    // 0x1810005c9: add rcx, rax
    rcx = v10527;

    // 0x1810005f8: mov rdx, r9
    rdx = v10342;

    // 0x1810005fb: imul rax, r9
    rax = v10587;

    // 0x181000609: imul rdx, rcx
    rdx = v10595;

    // 0x18100061e: sub rdx, rcx
    rdx = v10597;

    // 0x181000621: mov r9, rdx
    r9 = v10615;

    // 0x181000631: imul rdx, r10
    rdx = v10627;

    // 0x181000649: sub r9, rsi
    r9 = v10639;

    // 0x181000659: imul rdi, qword ptr [rbp - 0x28]
    rdi = v10671;

    // 0x18100067d: add rax, rcx
    rax = v10705;

    // 0x181000683: add rax, rsi
    rax = v10721;

    // 0x181000689: add rax, r8
    rax = v10737;

    // 0x18100069d: mov r12, r15
    r12 = v9368;

    // 0x1810006a7: pop rbp
    rbp = v2057;

    // 0x1803b6c9f: mov rsp, r12
    rsp = v10771;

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
    rcx = v9360;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9640;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9725;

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
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10173;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v10402;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v10815;

    // 0x180185aa0: mov rbx, rcx
    rbx = v10813;

    // 0x180185aad: mov rdx, rcx
    rdx = v10813;

    // 0x180185ab0: imul rdx, rax
    rdx = t97;

    // 0x180185ab4: mov r15, rdx
    r15 = v10965;

    // 0x180185ab7: shr r15, 0x20
    r15 = t98;

    // 0x180185abb: mov rcx, rdx
    rcx = v10965;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t99;

    // 0x180185ac2: shr r15, cl
    r15 = t100;

    // 0x180185ac5: xor r15, rdx
    r15 = t101;

    // 0x180185ac8: imul r15, rax
    r15 = t102;

    // 0x180185acc: xor r15, rbx
    r15 = t103;

    // 0x180185ad9: imul rax, r15
    rax = t104;

    // 0x180185ae4: neg rax
    rax = t105;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t106;

    // 0x180185b00: neg rax
    rax = t107;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t108;

    // 0x180185b1c: neg rax
    rax = t109;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t110;

    // 0x180185b38: neg rax
    rax = t111;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t112;

    // 0x180185b57: xor r8, rbx
    r8 = t113;

    // 0x180185b5a: xor r8, rax
    r8 = t114;

    // 0x180185b67: imul rax, r15
    rax = t115;

    // 0x180185b72: sub r9, rax
    r9 = t116;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t117;
    *(uint8_t*)0x7fff001fee4e = t118;
    *(uint8_t*)0x7fff001fee4d = t119;
    *(uint8_t*)0x7fff001fee4c = t120;
    *(uint8_t*)0x7fff001fee4b = t121;
    *(uint8_t*)0x7fff001fee4a = t122;
    *(uint8_t*)0x7fff001fee49 = t123;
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
    *(uint8_t*)0x7fff001fee7f = t124;
    *(uint8_t*)0x7fff001fee7e = t125;
    *(uint8_t*)0x7fff001fee7d = t126;
    *(uint8_t*)0x7fff001fee7c = t127;
    *(uint8_t*)0x7fff001fee7b = t128;
    *(uint8_t*)0x7fff001fee7a = t129;
    *(uint8_t*)0x7fff001fee79 = t130;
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
    *(uint8_t*)0x7fff001fee27 = t131;
    *(uint8_t*)0x7fff001fee26 = t132;
    *(uint8_t*)0x7fff001fee25 = t133;
    *(uint8_t*)0x7fff001fee24 = t134;
    *(uint8_t*)0x7fff001fee23 = t135;
    *(uint8_t*)0x7fff001fee22 = t136;
    *(uint8_t*)0x7fff001fee21 = t137;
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
    *(uint8_t*)0x7fff001feebf = t138;
    *(uint8_t*)0x7fff001feebe = t139;
    *(uint8_t*)0x7fff001feebd = t140;
    *(uint8_t*)0x7fff001feebc = t141;
    *(uint8_t*)0x7fff001feebb = t142;
    *(uint8_t*)0x7fff001feeba = t143;
    *(uint8_t*)0x7fff001feeb9 = t144;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t145;
    *(uint8_t*)0x7fff001feec6 = t146;
    *(uint8_t*)0x7fff001feec5 = t147;
    *(uint8_t*)0x7fff001feec4 = t148;
    *(uint8_t*)0x7fff001feec3 = t149;
    *(uint8_t*)0x7fff001feec2 = t150;
    *(uint8_t*)0x7fff001feec1 = t151;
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
    *(uint8_t*)0x7fff001feee7 = t152;
    *(uint8_t*)0x7fff001feee6 = t153;
    *(uint8_t*)0x7fff001feee5 = t154;
    *(uint8_t*)0x7fff001feee4 = t155;
    *(uint8_t*)0x7fff001feee3 = t156;
    *(uint8_t*)0x7fff001feee2 = t157;
    *(uint8_t*)0x7fff001feee1 = t158;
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
    *(uint8_t*)0x7fff001feeff = t159;
    *(uint8_t*)0x7fff001feefe = t160;
    *(uint8_t*)0x7fff001feefd = t161;
    *(uint8_t*)0x7fff001feefc = t162;
    *(uint8_t*)0x7fff001feefb = t163;
    *(uint8_t*)0x7fff001feefa = t164;
    *(uint8_t*)0x7fff001feef9 = t165;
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
    *(uint8_t*)0x7fff001fef0f = t166;
    *(uint8_t*)0x7fff001fef0e = t167;
    *(uint8_t*)0x7fff001fef0d = t168;
    *(uint8_t*)0x7fff001fef0c = t169;
    *(uint8_t*)0x7fff001fef0b = t170;
    *(uint8_t*)0x7fff001fef0a = t171;
    *(uint8_t*)0x7fff001fef09 = t172;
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
    *(uint8_t*)0x7fff001fef37 = t173;
    *(uint8_t*)0x7fff001fef36 = t174;
    *(uint8_t*)0x7fff001fef35 = t175;
    *(uint8_t*)0x7fff001fef34 = t176;
    *(uint8_t*)0x7fff001fef33 = t177;
    *(uint8_t*)0x7fff001fef32 = t178;
    *(uint8_t*)0x7fff001fef31 = t179;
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
    *(uint8_t*)0x7fff001fef67 = t180;
    *(uint8_t*)0x7fff001fef66 = t181;
    *(uint8_t*)0x7fff001fef65 = t182;
    *(uint8_t*)0x7fff001fef64 = t183;
    *(uint8_t*)0x7fff001fef63 = t184;
    *(uint8_t*)0x7fff001fef62 = t185;
    *(uint8_t*)0x7fff001fef61 = t186;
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
    *(uint8_t*)0x7fff001fef7f = t187;
    *(uint8_t*)0x7fff001fef7e = t188;
    *(uint8_t*)0x7fff001fef7d = t189;
    *(uint8_t*)0x7fff001fef7c = t190;
    *(uint8_t*)0x7fff001fef7b = t191;
    *(uint8_t*)0x7fff001fef7a = t192;
    *(uint8_t*)0x7fff001fef79 = t193;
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
    *(uint8_t*)0x7fff001fefbf = t194;
    *(uint8_t*)0x7fff001fefbe = t195;
    *(uint8_t*)0x7fff001fefbd = t196;
    *(uint8_t*)0x7fff001fefbc = t197;
    *(uint8_t*)0x7fff001fefbb = t198;
    *(uint8_t*)0x7fff001fefba = t199;
    *(uint8_t*)0x7fff001fefb9 = t200;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1804020a3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180057eee: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180057eff: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ffed74: push rbp
    *(uint8_t*)0x7fff001fee37 = t194;
    *(uint8_t*)0x7fff001fee36 = t195;
    *(uint8_t*)0x7fff001fee35 = t196;
    *(uint8_t*)0x7fff001fee34 = t197;
    *(uint8_t*)0x7fff001fee33 = t198;
    *(uint8_t*)0x7fff001fee32 = t199;
    *(uint8_t*)0x7fff001fee31 = t200;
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
    *(uint8_t*)0x7fff001fee2f = 0x52;

    // 0x180ffeeaa: mov qword ptr [rbp - 0xf0], r11
    *(uint64_t*)0x7fff001fed40 = v3099;

    // 0x180ffef04: cmp r9, rax
    *(bytes<0>*)<sym> = 0x99acfd14105145e9;

    // 0x180ffef11: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3297;

    // 0x180ffef30: cmp r15, rax
    *(bytes<0>*)<sym> = 0x8a50b305a4216ae1;

    // 0x180ffef46: cmp r15, rax
    *(bytes<0>*)<sym> = 0x8a50b305a4216ae2;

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
    *(bytes<0>*)<sym> = 0x3f7aa38edd86f648;

    // 0x180fff0b6: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3795;

    // 0x180fff0d4: cmp r15, rax
    *(bytes<0>*)<sym> = 0x41a24f8d3bad599f;

    // 0x180fff0da: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3858;

    // 0x180fff0ea: cmp r15, rax
    *(bytes<0>*)<sym> = 0x41a24f8d3bad59a0;

    // 0x180fff10e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x2d8ad1b26b041cb;

    // 0x180fff111: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180fff121: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x2d8ad1b26b041cc;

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
    *(uint8_t*)0x7fff001fed5f = t201;
    *(uint8_t*)0x7fff001fed5e = t202;
    *(uint8_t*)0x7fff001fed5d = t203;
    *(uint8_t*)0x7fff001fed5c = t204;
    *(uint8_t*)0x7fff001fed5b = t205;
    *(uint8_t*)0x7fff001fed5a = t206;
    *(uint8_t*)0x7fff001fed59 = t207;
    *(uint64_t*)0x7fff001fed58 = v4005;

    // 0x180fff171: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = t208;
    *(uint8_t*)0x7fff001fec7e = t209;
    *(uint8_t*)0x7fff001fec7d = t210;
    *(uint8_t*)0x7fff001fec7c = t211;
    *(uint8_t*)0x7fff001fec7b = t212;
    *(uint8_t*)0x7fff001fec7a = t213;
    *(uint8_t*)0x7fff001fec79 = t214;
    *(uint64_t*)0x7fff001fec78 = v4028;

    // 0x180fff182: mov qword ptr [rbp - 0x198], r9
    *(uint8_t*)0x7fff001fec9f = 0x9d;
    *(uint8_t*)0x7fff001fec9e = 0x5a;
    *(uint8_t*)0x7fff001fec9d = 0x72;
    *(uint8_t*)0x7fff001fec9c = 0xdc;
    *(uint8_t*)0x7fff001fec9b = 0x2b;
    *(uint8_t*)0x7fff001fec9a = 0xff;
    *(uint8_t*)0x7fff001fec99 = 0xba;
    *(uint64_t*)0x7fff001fec98 = v3996;

    // 0x180fff1a0: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = 0x73;
    *(uint8_t*)0x7fff001fec86 = 0x36;
    *(uint8_t*)0x7fff001fec85 = 0x76;
    *(uint8_t*)0x7fff001fec84 = 0xd;
    *(uint8_t*)0x7fff001fec83 = 0x9b;
    *(uint8_t*)0x7fff001fec82 = 0x66;
    *(uint8_t*)0x7fff001fec81 = 0xf4;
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
    *(uint8_t*)0x7fff001fecc7 = t215;
    *(uint8_t*)0x7fff001fecc6 = t216;
    *(uint8_t*)0x7fff001fecc5 = t217;
    *(uint8_t*)0x7fff001fecc4 = t218;
    *(uint8_t*)0x7fff001fecc3 = t219;
    *(uint8_t*)0x7fff001fecc2 = t220;
    *(uint8_t*)0x7fff001fecc1 = t221;
    *(uint64_t*)0x7fff001fecc0 = v4146;

    // 0x180fff1ce: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t222;
    *(uint8_t*)0x7fff001fecd6 = t223;
    *(uint8_t*)0x7fff001fecd5 = t224;
    *(uint8_t*)0x7fff001fecd4 = t225;
    *(uint8_t*)0x7fff001fecd3 = t226;
    *(uint8_t*)0x7fff001fecd2 = t227;
    *(uint8_t*)0x7fff001fecd1 = t228;
    *(uint64_t*)0x7fff001fecd0 = v4161;

    // 0x180fff1dc: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t229;
    *(uint8_t*)0x7fff001fecce = t230;
    *(uint8_t*)0x7fff001feccd = t231;
    *(uint8_t*)0x7fff001feccc = t232;
    *(uint8_t*)0x7fff001feccb = t233;
    *(uint8_t*)0x7fff001fecca = t234;
    *(uint8_t*)0x7fff001fecc9 = t235;
    *(uint64_t*)0x7fff001fecc8 = v4174;

    // 0x180fff1ea: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t236;
    *(uint8_t*)0x7fff001fed2e = t237;
    *(uint8_t*)0x7fff001fed2d = t238;
    *(uint8_t*)0x7fff001fed2c = t239;
    *(uint8_t*)0x7fff001fed2b = t240;
    *(uint8_t*)0x7fff001fed2a = t241;
    *(uint8_t*)0x7fff001fed29 = t242;
    *(uint64_t*)0x7fff001fed28 = v4187;

    // 0x180fff1f8: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v4200;

    // 0x180fff206: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t243;
    *(uint8_t*)0x7fff001fed16 = t244;
    *(uint8_t*)0x7fff001fed15 = t245;
    *(uint8_t*)0x7fff001fed14 = t246;
    *(uint8_t*)0x7fff001fed13 = t247;
    *(uint8_t*)0x7fff001fed12 = t248;
    *(uint8_t*)0x7fff001fed11 = t249;
    *(uint64_t*)0x7fff001fed10 = v4213;

    // 0x180fff214: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t250;
    *(uint8_t*)0x7fff001fecde = t251;
    *(uint8_t*)0x7fff001fecdd = t252;
    *(uint8_t*)0x7fff001fecdc = t253;
    *(uint8_t*)0x7fff001fecdb = t254;
    *(uint8_t*)0x7fff001fecda = t255;
    *(uint8_t*)0x7fff001fecd9 = t256;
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
    *(uint8_t*)0x7fff001feda7 = t257;
    *(uint8_t*)0x7fff001feda6 = t258;
    *(uint8_t*)0x7fff001feda5 = t259;
    *(uint8_t*)0x7fff001feda4 = t260;
    *(uint8_t*)0x7fff001feda3 = t261;
    *(uint8_t*)0x7fff001feda2 = t262;
    *(uint8_t*)0x7fff001feda1 = t263;
    *(uint64_t*)0x7fff001feda0 = v4121;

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
    *(uint8_t*)0x7fff001fede7 = 0xa1;
    *(uint8_t*)0x7fff001fede6 = 0x8f;
    *(uint8_t*)0x7fff001fede5 = 0x5e;
    *(uint8_t*)0x7fff001fede4 = 0x91;
    *(uint8_t*)0x7fff001fede3 = 0xd0;
    *(uint8_t*)0x7fff001fede2 = 0x6a;
    *(uint8_t*)0x7fff001fede1 = 0xc4;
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
    *(uint64_t*)0x7fff001feda0 = v4655;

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
    *(uint32_t*)0x7fff001feda0 = 0xc521871f;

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
    *(uint8_t*)0x7fff001feda1 = t264;
    *(uint16_t*)0x7fff001feda0 = t265;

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
    *(uint64_t*)0x7fff001feda0 = v6345;

    // 0x180fff8e1: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v6489;

    // 0x180fff8ef: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v6517;

    // 0x180fff900: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v6550;

    // 0x180fff961: mov r14d, edi
    *(bytes<0>*)<sym> = t266;

    // 0x180fff964: and r14d, r11d
    *(bytes<0>*)<sym> = t267;

    // 0x180fff967: lea edx, [rdi + 0xa8]
    *(bytes<0>*)<sym> = t268;

    // 0x180fff96d: and edx, r11d
    *(bytes<0>*)<sym> = t269;

    // 0x180fff977: mov r13d, r12d
    *(bytes<0>*)<sym> = t270;

    // 0x180fff97a: and r13d, r11d
    *(bytes<0>*)<sym> = t271;

    // 0x180fff97d: cmp edx, r14d
    *(bytes<0>*)<sym> = t272;

    // 0x180fff980: adc r12d, 0
    *(bytes<0>*)<sym> = t273;

    // 0x180fff984: and r11d, r12d
    *(bytes<0>*)<sym> = t274;

    // 0x180fff995: cmp r11d, r13d
    *(bytes<0>*)<sym> = t275;

    // 0x180fff9b7: movzx edx, r14w
    *(bytes<0>*)<sym> = t276;
    *(bytes<0>*)<sym> = t277;

    // 0x180fff9df: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t278;
    *(uint8_t*)0x7fff001fed7e = t279;
    *(uint8_t*)0x7fff001fed7d = t280;
    *(uint8_t*)0x7fff001fed7c = t281;
    *(uint8_t*)0x7fff001fed7b = t282;
    *(uint8_t*)0x7fff001fed7a = t283;
    *(uint8_t*)0x7fff001fed79 = t284;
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
    *(uint8_t*)0x7fff001fed5f = 0xfe;
    *(uint8_t*)0x7fff001fed5e = 0x38;
    *(uint8_t*)0x7fff001fed5d = 0x43;
    *(uint8_t*)0x7fff001fed5c = 0x66;
    *(uint8_t*)0x7fff001fed5b = 0x2c;
    *(uint8_t*)0x7fff001fed5a = 0x43;
    *(uint8_t*)0x7fff001fed59 = 0x6c;
    *(uint64_t*)0x7fff001fed58 = v6965;

    // 0x180fffa46: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6985;

    // 0x180fffa54: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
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
    *(bytes<0>*)<sym> = t285;

    // 0x180fffb26: mov ecx, eax
    *(bytes<0>*)<sym> = t286;

    // 0x180fffb66: mov ecx, eax
    *(bytes<0>*)<sym> = t287;

    // 0x180fffba6: mov ecx, eax
    *(bytes<0>*)<sym> = t288;

    // 0x180fffc06: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7524;

    // 0x180fffc6b: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7638;

    // 0x180fffc82: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x88e40a8b27e8fe8b;

    // 0x180fffc8b: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x180fffcd5: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xba83d6dbe41b1dbc;

    // 0x180fffcde: mov dword ptr [rbp - 0x118], ecx
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x180fffd1b: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint8_t*)0x7fff001feda7 = 0x51;
    *(uint8_t*)0x7fff001feda6 = 0xe4;
    *(uint8_t*)0x7fff001feda5 = 0xe1;
    *(uint8_t*)0x7fff001feda4 = 0x7c;
    *(uint8_t*)0x7fff001feda3 = 0xb5;
    *(uint8_t*)0x7fff001feda2 = 0x59;
    *(uint8_t*)0x7fff001feda1 = 0xc7;
    *(uint128_t*)0x7fff001feda0 = 0x51e4e17cb559c706;

    // 0x180fffd34: cmp r14, rax
    *(bytes<0>*)<sym> = 0x68155b8b8dec66d3;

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
    *(uint64_t*)0x7fff001fee18 = v7919;

    // 0x180fffd85: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x58;
    *(uint8_t*)0x7fff001fed4e = 0x58;
    *(uint8_t*)0x7fff001fed4d = 0xa8;
    *(uint8_t*)0x7fff001fed4c = 0xfb;
    *(uint8_t*)0x7fff001fed4b = 0x32;
    *(uint8_t*)0x7fff001fed4a = 0x26;
    *(uint8_t*)0x7fff001fed49 = 0xb3;
    *(uint64_t*)0x7fff001fed48 = v7994;

    // 0x180fffe2f: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v8052;

    // 0x180fffe36: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8219;

    // 0x180fffe56: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v8261;

    // 0x180fffea1: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v8352;

    // 0x180fffef0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd10eeced85db1dbd;

    // 0x180fffef6: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v8460;

    // 0x180ffff0b: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8479;

    // 0x180ffff41: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0xfb;
    *(uint8_t*)0x7fff001fed6e = 0xf1;
    *(uint8_t*)0x7fff001fed6d = 0xb6;
    *(uint8_t*)0x7fff001fed6c = 0xb7;
    *(uint8_t*)0x7fff001fed6b = 0x86;
    *(uint8_t*)0x7fff001fed6a = 0xb3;
    *(uint8_t*)0x7fff001fed69 = 0x89;
    *(uint64_t*)0x7fff001fed68 = v8552;

    // 0x180ffff54: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0x42;
    *(uint8_t*)0x7fff001fecfe = 0x2d;
    *(uint8_t*)0x7fff001fecfd = 0x6b;
    *(uint8_t*)0x7fff001fecfc = 0xc0;
    *(uint8_t*)0x7fff001fecfb = 0xbb;
    *(uint8_t*)0x7fff001fecfa = 0x49;
    *(uint8_t*)0x7fff001fecf9 = 0xe6;
    *(uint64_t*)0x7fff001fecf8 = v8236;

    // 0x180fffffb: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8777;

    // 0x181000010: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd4a92475a7a1af2d;

    // 0x18100006a: movups xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0xb7 = 0x0;
    *(uint8_t*)0xb6 = 0x0;
    *(uint8_t*)0xb5 = 0x0;
    *(uint8_t*)0xb4 = 0x0;
    *(uint8_t*)0xb3 = 0x0;
    *(uint8_t*)0xb2 = 0x0;
    *(uint8_t*)0xb1 = 0x0;
    *(uint8_t*)0xb0 = 0x0;
    *(uint8_t*)0xaf = 0x0;
    *(uint8_t*)0xae = 0x0;
    *(uint8_t*)0xad = 0x0;
    *(uint8_t*)0xac = 0x0;
    *(uint8_t*)0xab = 0x0;
    *(uint8_t*)0xaa = 0x0;
    *(uint8_t*)0xa9 = 0x0;
    *(uint128_t*)0xa8 = 0x0;

    // 0x181000084: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5cabc6ea27a29f5f;

    // 0x18100008b: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8925;

    // 0x1810000da: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x21cd61a1d5b98eb3;

    // 0x18100015c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x2f;
    *(uint8_t*)0x7fff001fee16 = 0xa2;
    *(uint8_t*)0x7fff001fee15 = 0x82;
    *(uint8_t*)0x7fff001fee14 = 0x4a;
    *(uint8_t*)0x7fff001fee13 = 0x25;
    *(uint8_t*)0x7fff001fee12 = 0x1c;
    *(uint8_t*)0x7fff001fee11 = 0x68;
    *(uint64_t*)0x7fff001fee10 = v9180;

    // 0x1810001f1: mov qword ptr [r15], r8
    *(uint8_t*)0x7fff001fee47 = 0x2f;
    *(uint8_t*)0x7fff001fee46 = 0xa2;
    *(uint8_t*)0x7fff001fee45 = 0x82;
    *(uint8_t*)0x7fff001fee44 = 0x4a;
    *(uint8_t*)0x7fff001fee43 = 0x25;
    *(uint8_t*)0x7fff001fee42 = 0x1c;
    *(uint8_t*)0x7fff001fee41 = 0x68;
    *(uint64_t*)0x7fff001fee40 = v9188;

    // 0x1810001f4: mov qword ptr [r15 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t289;
    *(uint8_t*)0x7fff001feebe = t290;
    *(uint8_t*)0x7fff001feebd = t291;
    *(uint8_t*)0x7fff001feebc = t292;
    *(uint8_t*)0x7fff001feebb = t293;
    *(uint8_t*)0x7fff001feeba = t294;
    *(uint8_t*)0x7fff001feeb9 = t295;
    *(uint64_t*)0x7fff001feeb8 = v9360;

    // 0x1810002b2: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9178;

    // 0x1810002c0: mov qword ptr [r15 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t296;
    *(uint8_t*)0x7fff001feec6 = t297;
    *(uint8_t*)0x7fff001feec5 = t298;
    *(uint8_t*)0x7fff001feec4 = t299;
    *(uint8_t*)0x7fff001feec3 = t300;
    *(uint8_t*)0x7fff001feec2 = t301;
    *(uint8_t*)0x7fff001feec1 = t302;
    *(uint64_t*)0x7fff001feec0 = v9640;

    // 0x1810002e3: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9682;

    // 0x1810003a5: mov qword ptr [r15 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t303;
    *(uint8_t*)0x7fff001feefe = t304;
    *(uint8_t*)0x7fff001feefd = t305;
    *(uint8_t*)0x7fff001feefc = t306;
    *(uint8_t*)0x7fff001feefb = t307;
    *(uint8_t*)0x7fff001feefa = t308;
    *(uint8_t*)0x7fff001feef9 = t309;
    *(uint64_t*)0x7fff001feef8 = v9725;

    // 0x1810003c5: mov qword ptr [r15 + 0x148], rdi
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v9937;

    // 0x1810003cc: mov qword ptr [r15 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v9929;

    // 0x181000428: mov qword ptr [r15 + 0x158], rdi
    *(uint64_t*)0x7fff001fef98 = v10050;

    // 0x18100042f: mov qword ptr [r15 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v10042;

    // 0x1810004b2: mov qword ptr [r15 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10173;

    // 0x181000552: mov qword ptr [r15 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t310;
    *(uint8_t*)0x7fff001fefbe = t311;
    *(uint8_t*)0x7fff001fefbd = t312;
    *(uint8_t*)0x7fff001fefbc = t313;
    *(uint8_t*)0x7fff001fefbb = t314;
    *(uint8_t*)0x7fff001fefba = t315;
    *(uint8_t*)0x7fff001fefb9 = t316;
    *(uint64_t*)0x7fff001fefb8 = v10402;

    // 0x181000589: mov qword ptr [r15 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v10471;

    // 0x181000590: mov qword ptr [r15 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v10463;

    // 0x1810005cc: mov qword ptr [r15 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v10539;

    // 0x1810005e7: mov qword ptr [r15 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10568;

    // 0x1803b6ca2: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x6c;
    *(uint64_t*)0x7fff001fee38 = 0x1803b6ca7;

    // 0x1803b6caf: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x6c;
    *(uint64_t*)0x7fff001feff8 = 0x1803b6cb4;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t317;
    *(uint8_t*)0x7fff001feff6 = t318;
    *(uint8_t*)0x7fff001feff5 = t319;
    *(uint8_t*)0x7fff001feff4 = t320;
    *(uint8_t*)0x7fff001feff3 = t321;
    *(uint8_t*)0x7fff001feff2 = t322;
    *(uint8_t*)0x7fff001feff1 = t323;
    *(uint64_t*)0x7fff001feff0 = v10821;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t324;
    *(uint8_t*)0x7fff001fefee = t325;
    *(uint8_t*)0x7fff001fefed = t326;
    *(uint8_t*)0x7fff001fefec = t327;
    *(uint8_t*)0x7fff001fefeb = t328;
    *(uint8_t*)0x7fff001fefea = t329;
    *(uint8_t*)0x7fff001fefe9 = t330;
    *(uint64_t*)0x7fff001fefe8 = v10825;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v10835;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t331;
    *(uint8_t*)0x7fff001fefde = t332;
    *(uint8_t*)0x7fff001fefdd = t333;
    *(uint8_t*)0x7fff001fefdc = t334;
    *(uint8_t*)0x7fff001fefdb = t335;
    *(uint8_t*)0x7fff001fefda = t336;
    *(uint8_t*)0x7fff001fefd9 = t337;
    *(uint64_t*)0x7fff001fefd8 = v10841;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t338;
    *(uint8_t*)0x7fff001fefd6 = t339;
    *(uint8_t*)0x7fff001fefd5 = t340;
    *(uint8_t*)0x7fff001fefd4 = t341;
    *(uint8_t*)0x7fff001fefd3 = t342;
    *(uint8_t*)0x7fff001fefd2 = t343;
    *(uint8_t*)0x7fff001fefd1 = t344;
    *(uint64_t*)0x7fff001fefd0 = v10799;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t345;
    *(uint8_t*)0x7fff001fefce = t346;
    *(uint8_t*)0x7fff001fefcd = t347;
    *(uint8_t*)0x7fff001fefcc = t348;
    *(uint8_t*)0x7fff001fefcb = t349;
    *(uint8_t*)0x7fff001fefca = t350;
    *(uint8_t*)0x7fff001fefc9 = t351;
    *(uint64_t*)0x7fff001fefc8 = v10833;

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
    *(uint8_t*)0x0 = t352;
    *(uint8_t*)0x0 = t352;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t353;
    *(uint8_t*)0x0 = t353;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t354;
    *(uint8_t*)0x0 = t354;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t355;
    *(uint8_t*)0x0 = t355;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t356;
    *(uint8_t*)0x0 = t356;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t357;
    *(uint8_t*)0x0 = t357;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t358;
    *(uint8_t*)0x0 = t358;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t359;
    *(uint8_t*)0x0 = t359;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t360;
    *(uint8_t*)0x0 = t360;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t361;
    *(uint8_t*)0x0 = t361;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t362;
    *(uint8_t*)0x0 = t362;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t363;
    *(uint8_t*)0x0 = t363;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t364;
    *(uint8_t*)0x0 = t364;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t365;
    *(uint8_t*)0x0 = t365;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t366;
    *(uint8_t*)0x0 = t366;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t367;
    *(uint8_t*)0x0 = t367;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t368;
    *(uint8_t*)0x0 = t368;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;
```
