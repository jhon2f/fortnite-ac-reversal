# Devirtualized pseudocode — chain driver_140459572

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140459572` |
| seed | `0x36246ac9c59e6236` |
| insns_emulated | `1306` |
| expected_insns | `1161` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1145 |
| raw mem_writes | 1789 |
| stmts after lifting | 2934 |
| constant-only writes before fold | 1994 |
| constant-only writes after fold  | 1994 |
| byte-stores coalesced | 180 |
| stmts killed by DCE | 1244 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x284e605932263a14
   r13 = 0x0
   rsp = 0x7fff001fee00
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v4333 - v3839)
    t2 = (v4349 - v3839)
    t3 = (v4359 - v4345)
    t4 = (v4345 + v3839)
    t5 = (v4411 + v4335)
    t6 = (v4411 + v4351)
    t7 = (v4421 - v4429)
    t8 = (v4402 + v3839)
    t9 = (v4441 + v4429)
   t10 = (v4449 + v4457)
   t11 = (v4501 + v4335)
   t12 = (v4501 + v4351)
   t13 = (v4525 - v4521)
   t14 = (v4521 + v4511)
   t15 = (v4535 + v3839)
   t16 = (v4585 + v4335)
   t17 = (v4585 + v4351)
   t18 = (v4595 - v4603)
   t19 = (v4576 + v3839)
   t20 = (v4615 + v4603)
   t21 = (v4623 + v4631)
   t22 = (v4335 + v4675)
   t23 = (v4675 + v4351)
   t24 = (v4666 + v3839)
   t25 = (v4691 - v4707)
   t26 = (v4699 + v4707)
   t27 = (v4719 + v4727)
   t28 = (v7035 - v6215)
   t29 = (v7082 - v6215)
   t30 = (v7076 - v7106)
   t31 = (v7122 - v7104)
   t32 = (v7104 + v7100)
   t33 = (v7124 - v7100)
   t34 = (v7132 + v7144)
   t35 = (v7134 - v7144)
   t36 = (v7182 + v7148)
   t37 = zext<?>(v7275)
   t38 = (v7280 - v7282)
   t39 = (v7282 + v7310)
   t40 = zext<?>(v7337)
   t41 = zext<?>(v7367)
   t42 = concat(0x0, (((~(v7384) & ~(v7388)) == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v7392)
   t44 = zext<?>(v7409)
   t45 = zext<?>(v7417)
   t46 = zext<?>(v7425)
   t47 = zext<?>(v7442)
   t48 = concat(extract<63:8>(v7443), extract<7:0>(v7442))
   t49 = concat(0x0, (((~(v7460) & ~(v7464)) == 1) ? 0x1 : 0x0))
   t50 = concat(extract<63:8>(v7393), ((v7473 == 1) ? 0x1 : 0x0))
   t51 = concat(0x0, ((((~(v7384) & ~(v7388)) == 1) ? 0x1 : 0x0) & ((v7473 == 1) ? 0x1 : 0x0)))
   t52 = concat(0x0, (((((~(v7384) & ~(v7388)) == 1) ? 0x1 : 0x0) & ((v7473 == 1) ? 0x1 : 0x0)) | (((~(v7460) & ~(v7464)) == 1) ? 0x1 : 0x0)))
   t53 = concat(0x0, ((((((~(v7384) & ~(v7388)) == 1) ? 0x1 : 0x0) & ((v7473 == 1) ? 0x1 : 0x0)) | (((~(v7460) & ~(v7464)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7442)))
   t54 = zext<?>(v7500)
   t55 = zext<?>(v7503)
   t56 = zext<?>(v7511)
   t57 = zext<?>(v7519)
   t58 = (v7527 - v7314)
   t59 = (v7545 + v7553)
   t60 = (v7553 - v7314)
   t61 = (v7314 + v7539)
   t62 = (v7310 + v7539)
   t63 = (v7574 - v7539)
   t64 = -(v7584)
   t65 = (v7582 + v7610)
   t66 = (v7592 - v7610)
   t67 = (v7632 + v7614)
   t68 = (v7646 * v7648)
   t69 = (v7669 * v7667)
   t70 = (v7671 + v7650)
   t71 = (v7663 * v7644)
   t72 = (v7687 * v7648)
   t73 = (v7648 * v7667)
   t74 = (v7689 + v7683)
   t75 = (v7693 + v7683)
   t76 = (v7737 - v7735)
   t77 = (v7735 + v7747)
   t78 = (v6215 - v7751)
   t79 = (v7751 + v7769)
   t80 = (v7769 + v7759)
   t81 = -(v7783)
   t82 = (v7821 + v7717)
   t83 = (v7810 + v7781)
   t84 = -(v7851)
   t85 = (v7873 + v7851)
   t86 = -(v7877)
   t87 = (v7901 + v7885)
   t88 = (v8142 + v3323)
   t89 = (v8220 - v7977)
   t90 = (v8240 - v8247)
   t91 = (v8265 + v8257)
   t92 = (v8222 - v8279)
   t93 = (v8304 - v8247)
   t94 = (v8306 + v8297)
   t95 = (v8314 - v8275)
   t96 = (v8326 - v8322)
   t97 = (v8342 + v8334)
   t98 = (v8275 + v8247)
   t99 = (v8356 + v8322)
  t100 = (v8364 + v8352)
  t101 = (v9064 * v9062)
  t102 = (v9070 >> 0x20)
  t103 = (v9079 >> 0x3c)
  t104 = (v9072 >> (zext<64>(extract<7:0>(v9081)) & 0x3f))
  t105 = (v9088 ^ v9066)
  t106 = (v9097 * v9062)
  t107 = (v9104 ^ v9060)
  t108 = (v9115 * v9108)
  t109 = (v9121 ^ v9117)
  t110 = concat(extract<63:8>(v9123), 0x0)
  t111 = concat(extract<63:8>(v9123), 0x8)
  t112 = extract<63:56>(v2048)
  t113 = extract<55:48>(v2048)
  t114 = extract<47:40>(v2048)
  t115 = extract<39:32>(v2048)
  t116 = extract<31:24>(v2048)
  t117 = extract<23:16>(v2048)
  t118 = extract<15:8>(v2048)
  t119 = extract<63:56>(v2050)
  t120 = extract<55:48>(v2050)
  t121 = extract<47:40>(v2050)
  t122 = extract<39:32>(v2050)
  t123 = extract<31:24>(v2050)
  t124 = extract<23:16>(v2050)
  t125 = extract<15:8>(v2050)
  t126 = extract<63:56>(v2054)
  t127 = extract<55:48>(v2054)
  t128 = extract<47:40>(v2054)
  t129 = extract<39:32>(v2054)
  t130 = extract<31:24>(v2054)
  t131 = extract<23:16>(v2054)
  t132 = extract<15:8>(v2054)
  t133 = extract<63:56>(v2058)
  t134 = extract<55:48>(v2058)
  t135 = extract<47:40>(v2058)
  t136 = extract<39:32>(v2058)
  t137 = extract<31:24>(v2058)
  t138 = extract<23:16>(v2058)
  t139 = extract<15:8>(v2058)
  t140 = extract<63:56>(v2056)
  t141 = extract<55:48>(v2056)
  t142 = extract<47:40>(v2056)
  t143 = extract<39:32>(v2056)
  t144 = extract<31:24>(v2056)
  t145 = extract<23:16>(v2056)
  t146 = extract<15:8>(v2056)
  t147 = extract<63:56>(v2051)
  t148 = extract<55:48>(v2051)
  t149 = extract<47:40>(v2051)
  t150 = extract<39:32>(v2051)
  t151 = extract<31:24>(v2051)
  t152 = extract<23:16>(v2051)
  t153 = extract<15:8>(v2051)
  t154 = extract<63:56>(v2053)
  t155 = extract<55:48>(v2053)
  t156 = extract<47:40>(v2053)
  t157 = extract<39:32>(v2053)
  t158 = extract<31:24>(v2053)
  t159 = extract<23:16>(v2053)
  t160 = extract<15:8>(v2053)
  t161 = extract<63:56>(v2055)
  t162 = extract<55:48>(v2055)
  t163 = extract<47:40>(v2055)
  t164 = extract<39:32>(v2055)
  t165 = extract<31:24>(v2055)
  t166 = extract<23:16>(v2055)
  t167 = extract<15:8>(v2055)
  t168 = extract<63:56>(v2057)
  t169 = extract<55:48>(v2057)
  t170 = extract<47:40>(v2057)
  t171 = extract<39:32>(v2057)
  t172 = extract<31:24>(v2057)
  t173 = extract<23:16>(v2057)
  t174 = extract<15:8>(v2057)
  t175 = extract<63:56>(v2403)
  t176 = extract<55:48>(v2403)
  t177 = extract<47:40>(v2403)
  t178 = extract<39:32>(v2403)
  t179 = extract<31:24>(v2403)
  t180 = extract<23:16>(v2403)
  t181 = extract<15:8>(v2403)
  t182 = extract<63:56>(v2059)
  t183 = extract<55:48>(v2059)
  t184 = extract<47:40>(v2059)
  t185 = extract<39:32>(v2059)
  t186 = extract<31:24>(v2059)
  t187 = extract<23:16>(v2059)
  t188 = extract<15:8>(v2059)
  t189 = extract<63:56>(v2049)
  t190 = extract<55:48>(v2049)
  t191 = extract<47:40>(v2049)
  t192 = extract<39:32>(v2049)
  t193 = extract<31:24>(v2049)
  t194 = extract<23:16>(v2049)
  t195 = extract<15:8>(v2049)
  t196 = extract<63:56>(v3787)
  t197 = extract<55:48>(v3787)
  t198 = extract<47:40>(v3787)
  t199 = extract<39:32>(v3787)
  t200 = extract<31:24>(v3787)
  t201 = extract<23:16>(v3787)
  t202 = extract<15:8>(v3787)
  t203 = extract<63:56>(v3813)
  t204 = extract<55:48>(v3813)
  t205 = extract<47:40>(v3813)
  t206 = extract<39:32>(v3813)
  t207 = extract<31:24>(v3813)
  t208 = extract<23:16>(v3813)
  t209 = extract<15:8>(v3813)
  t210 = extract<63:56>(v3826)
  t211 = extract<55:48>(v3826)
  t212 = extract<47:40>(v3826)
  t213 = extract<39:32>(v3826)
  t214 = extract<31:24>(v3826)
  t215 = extract<23:16>(v3826)
  t216 = extract<15:8>(v3826)
  t217 = extract<63:56>(v3854)
  t218 = extract<55:48>(v3854)
  t219 = extract<47:40>(v3854)
  t220 = extract<39:32>(v3854)
  t221 = extract<31:24>(v3854)
  t222 = extract<23:16>(v3854)
  t223 = extract<15:8>(v3854)
  t224 = extract<63:56>(v3867)
  t225 = extract<55:48>(v3867)
  t226 = extract<47:40>(v3867)
  t227 = extract<39:32>(v3867)
  t228 = extract<31:24>(v3867)
  t229 = extract<23:16>(v3867)
  t230 = extract<15:8>(v3867)
  t231 = extract<63:56>(v3880)
  t232 = extract<55:48>(v3880)
  t233 = extract<47:40>(v3880)
  t234 = extract<39:32>(v3880)
  t235 = extract<31:24>(v3880)
  t236 = extract<23:16>(v3880)
  t237 = extract<15:8>(v3880)
  t238 = extract<63:56>(v3893)
  t239 = extract<55:48>(v3893)
  t240 = extract<47:40>(v3893)
  t241 = extract<39:32>(v3893)
  t242 = extract<31:24>(v3893)
  t243 = extract<23:16>(v3893)
  t244 = extract<15:8>(v3893)
  t245 = extract<63:56>(v3919)
  t246 = extract<55:48>(v3919)
  t247 = extract<47:40>(v3919)
  t248 = extract<39:32>(v3919)
  t249 = extract<31:24>(v3919)
  t250 = extract<23:16>(v3919)
  t251 = extract<15:8>(v3919)
  t252 = extract<63:56>(v6086)
  t253 = extract<55:48>(v6086)
  t254 = extract<47:40>(v6086)
  t255 = extract<39:32>(v6086)
  t256 = extract<31:24>(v6086)
  t257 = extract<23:16>(v6086)
  t258 = extract<15:8>(v6086)
  t259 = extract<63:56>(v7186)
  t260 = extract<55:48>(v7186)
  t261 = extract<47:40>(v7186)
  t262 = extract<39:32>(v7186)
  t263 = extract<31:24>(v7186)
  t264 = extract<23:16>(v7186)
  t265 = extract<15:8>(v7186)
  t266 = (0xce099999 * extract<31:0>(v3880))
  t267 = (v7275 & 0x3fff)
  t268 = (v7275 >> 0xe)
  t269 = -(extract<15:0>(v7337))
  t270 = (v7367 + extract<31:0>(v7390))
  t271 = (0x3fff & v7392)
  t272 = (v7392 << 0xe)
  t273 = (v7417 | v7337)
  t274 = (v7275 >> 0x1c)
  t275 = -(extract<15:0>(v7409))
  t276 = (v7392 & 0x3fff)
  t277 = ((((((~(v7384) & ~(v7388)) == 1) ? 0x1 : 0x0) & ((v7473 == 1) ? 0x1 : 0x0)) | (((~(v7460) & ~(v7464)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7442))
  t278 = zext<?>(v7499)
  t279 = (v7500 << 0x1c)
  t280 = (v7425 & 0xfffffff)
  t281 = (v7511 | v7503)
  t282 = extract<63:56>(v7555)
  t283 = extract<55:48>(v7555)
  t284 = extract<47:40>(v7555)
  t285 = extract<39:32>(v7555)
  t286 = extract<31:24>(v7555)
  t287 = extract<23:16>(v7555)
  t288 = extract<15:8>(v7555)
  t289 = extract<63:56>(v8014)
  t290 = extract<55:48>(v8014)
  t291 = extract<47:40>(v8014)
  t292 = extract<39:32>(v8014)
  t293 = extract<31:24>(v8014)
  t294 = extract<23:16>(v8014)
  t295 = extract<15:8>(v8014)
  t296 = extract<63:56>(v7636)
  t297 = extract<55:48>(v7636)
  t298 = extract<47:40>(v7636)
  t299 = extract<39:32>(v7636)
  t300 = extract<31:24>(v7636)
  t301 = extract<23:16>(v7636)
  t302 = extract<15:8>(v7636)
  t303 = extract<63:56>(v7825)
  t304 = extract<55:48>(v7825)
  t305 = extract<47:40>(v7825)
  t306 = extract<39:32>(v7825)
  t307 = extract<31:24>(v7825)
  t308 = extract<23:16>(v7825)
  t309 = extract<15:8>(v7825)
  t310 = extract<63:56>(v7833)
  t311 = extract<55:48>(v7833)
  t312 = extract<47:40>(v7833)
  t313 = extract<39:32>(v7833)
  t314 = extract<31:24>(v7833)
  t315 = extract<23:16>(v7833)
  t316 = extract<15:8>(v7833)
  t317 = extract<63:56>(v7905)
  t318 = extract<55:48>(v7905)
  t319 = extract<47:40>(v7905)
  t320 = extract<39:32>(v7905)
  t321 = extract<31:24>(v7905)
  t322 = extract<23:16>(v7905)
  t323 = extract<15:8>(v7905)
  t324 = extract<63:56>(v7979)
  t325 = extract<55:48>(v7979)
  t326 = extract<47:40>(v7979)
  t327 = extract<39:32>(v7979)
  t328 = extract<31:24>(v7979)
  t329 = extract<23:16>(v7979)
  t330 = extract<15:8>(v7979)
  t331 = extract<63:56>(v8146)
  t332 = extract<55:48>(v8146)
  t333 = extract<47:40>(v8146)
  t334 = extract<39:32>(v8146)
  t335 = extract<31:24>(v8146)
  t336 = extract<23:16>(v8146)
  t337 = extract<15:8>(v8146)
  t338 = extract<63:56>(v8372)
  t339 = extract<55:48>(v8372)
  t340 = extract<47:40>(v8372)
  t341 = extract<39:32>(v8372)
  t342 = extract<31:24>(v8372)
  t343 = extract<23:16>(v8372)
  t344 = extract<15:8>(v8372)
  t345 = extract<63:56>(v8827)
  t346 = extract<55:48>(v8827)
  t347 = extract<47:40>(v8827)
  t348 = extract<39:32>(v8827)
  t349 = extract<31:24>(v8827)
  t350 = extract<23:16>(v8827)
  t351 = extract<15:8>(v8827)
  t352 = extract<63:56>(v8803)
  t353 = extract<55:48>(v8803)
  t354 = extract<47:40>(v8803)
  t355 = extract<39:32>(v8803)
  t356 = extract<31:24>(v8803)
  t357 = extract<23:16>(v8803)
  t358 = extract<15:8>(v8803)
  t359 = extract<63:56>(v8825)
  t360 = extract<55:48>(v8825)
  t361 = extract<47:40>(v8825)
  t362 = extract<39:32>(v8825)
  t363 = extract<31:24>(v8825)
  t364 = extract<23:16>(v8825)
  t365 = extract<15:8>(v8825)
  t366 = extract<63:56>(v8811)
  t367 = extract<55:48>(v8811)
  t368 = extract<47:40>(v8811)
  t369 = extract<39:32>(v8811)
  t370 = extract<31:24>(v8811)
  t371 = extract<23:16>(v8811)
  t372 = extract<15:8>(v8811)
  t373 = extract<63:56>(v8843)
  t374 = extract<55:48>(v8843)
  t375 = extract<47:40>(v8843)
  t376 = extract<39:32>(v8843)
  t377 = extract<31:24>(v8843)
  t378 = extract<23:16>(v8843)
  t379 = extract<15:8>(v8843)
  t380 = extract<63:56>(v8841)
  t381 = extract<55:48>(v8841)
  t382 = extract<47:40>(v8841)
  t383 = extract<39:32>(v8841)
  t384 = extract<31:24>(v8841)
  t385 = extract<23:16>(v8841)
  t386 = extract<15:8>(v8841)
  t387 = (v9123 - 0x40)
  t388 = (v9123 - 0x320)
  t389 = extract<63:56>(v9058)
  t390 = extract<55:48>(v9058)
  t391 = extract<47:40>(v9058)
  t392 = extract<39:32>(v9058)
  t393 = extract<31:24>(v9058)
  t394 = extract<23:16>(v9058)
  t395 = extract<15:8>(v9058)
  t396 = extract<63:56>(v9123)
  t397 = extract<55:48>(v9123)
  t398 = extract<47:40>(v9123)
  t399 = extract<39:32>(v9123)
  t400 = extract<31:24>(v9123)
  t401 = extract<23:16>(v9123)
  t402 = extract<15:8>(v9123)
  t403 = extract<63:56>(v9060)
  t404 = extract<55:48>(v9060)
  t405 = extract<47:40>(v9060)
  t406 = extract<39:32>(v9060)
  t407 = extract<31:24>(v9060)
  t408 = extract<23:16>(v9060)
  t409 = extract<15:8>(v9060)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d154d6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1423f8c46: mov rbp, rsp
    rbp = v2770;

    // 0x1423f8c57: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1423f8c63: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1423f8c6b: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1423f8c91: mov rsi, rax
    rsi = v2816;

    // 0x1423f8c94: mov rdi, rax
    rdi = v2816;

    // 0x1423f8c97: xor rsi, rdx
    rsi = v2831;

    // 0x1423f8c9e: mov rcx, rsi
    rcx = v2844;

    // 0x1423f8ca5: mov rax, rsi
    rax = v2844;

    // 0x1423f8cb2: mov r11, r9
    r11 = v2873;

    // 0x1423f8cca: mov rsi, rdi
    rsi = v2835;

    // 0x1423f8ccd: mov r9, rdi
    r9 = v2835;

    // 0x1423f8cd0: xor rsi, rdx
    rsi = v2905;

    // 0x1423f8cd7: mov rcx, rsi
    rcx = v2918;

    // 0x1423f8cde: mov rdi, rsi
    rdi = v2918;

    // 0x1423f8cf2: mov rdx, rdi
    rdx = v2954;

    // 0x1423f8d02: mov r8, rcx
    r8 = v2969;

    // 0x1423f8d13: mov rsi, r9
    rsi = v2909;

    // 0x1423f8d1d: xor rsi, rax
    rsi = v2989;

    // 0x1423f8d24: mov rcx, rsi
    rcx = v3011;

    // 0x1423f8d2b: mov rdi, rsi
    rdi = v3011;

    // 0x1423f8d66: or rcx, r8
    rcx = v2976;

    // 0x1423f8d76: xor r9, rdi
    r9 = v3115;

    // 0x1423f8d7d: mov rcx, r9
    rcx = v3124;

    // 0x1423f8d84: mov r10, r9
    r10 = v3124;

    // 0x1423f8dbe: imul rdi, rcx
    rdi = v3202;

    // 0x1423f8e04: mov r14, r9
    r14 = v3296;

    // 0x1423f8e18: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2803;

    // 0x1423f8e29: mov rax, qword ptr [rbp - 0xb8]
    rax = v2673;

    // 0x1423f8e3e: mov r10, r15
    r10 = v3344;

    // 0x1423f8e48: mov rcx, r10
    rcx = v3357;

    // 0x1423f8e4f: mov r9, r10
    r9 = v3357;

    // 0x1423f8e66: mov rax, r15
    rax = v3344;

    // 0x1423f8e70: mov rcx, rax
    rcx = v3404;

    // 0x1423f8e77: mov rbx, rax
    rbx = v3404;

    // 0x1423f8e8c: mov rax, rbx
    rax = v3444;

    // 0x1423f8e8f: mov rbx, r14
    rbx = v3298;

    // 0x1423f8e92: or rbx, r13
    rbx = v3247;

    // 0x1423f8ea9: imul r12, rbx
    r12 = v3488;

    // 0x1423f8ed4: mov r10, r15
    r10 = v3344;

    // 0x1423f8ede: mov rcx, r10
    rcx = v3553;

    // 0x1423f8ee5: mov r14, r10
    r14 = v3553;

    // 0x1423f8f26: mov rcx, r15
    rcx = v3636;

    // 0x1423f8f2d: mov r14, r15
    r14 = v3636;

    // 0x1423f8f56: or r8, qword ptr [rbp - 0x30]
    r8 = v3081;

    // 0x1423f8f5a: mov r11, r13
    r11 = v3247;

    // 0x1423f8f64: mov r13, qword ptr [rbp - 0x68]
    r13 = v2818;

    // 0x1423f8f7f: or r8, qword ptr [rbp - 0x38]
    r8 = v2969;

    // 0x1423f8f83: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2673;

    // 0x1423f8f98: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x1423f8fa2: mov rax, qword ptr [rsi + 8]
    rax = v2048;

    // 0x1423f8fb8: mov rax, qword ptr [rsi + 0x30]
    rax = v2050;

    // 0x1423f8fc3: mov rax, qword ptr [rsi + 0x50]
    rax = v2054;

    // 0x1423f8fce: mov r11, qword ptr [rsi + 0x88]
    r11 = v2058;

    // 0x1423f8fd5: mov rdx, qword ptr [rsi + 0xc0]
    rdx = v2390;

    // 0x1423f8fe3: mov rax, qword ptr [rsi + 0xe8]
    rax = v2051;

    // 0x1423f8ff1: mov rax, qword ptr [rsi + 0xf8]
    rax = v2053;

    // 0x1423f8fff: mov rax, qword ptr [rsi + 0x120]
    rax = v2057;

    // 0x1423f900a: mov rax, qword ptr [rsi + 0x150]
    rax = v2403;

    // 0x1423f9026: mov rax, qword ptr [rsi + 0x170]
    rax = v2049;

    // 0x1423f9068: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3296;

    // 0x1423f9077: or rsi, rcx
    rsi = v4021;

    // 0x1423f9084: imul r9, rsi
    r9 = v4030;

    // 0x1423f9092: mov rax, rsi
    rax = v4023;

    // 0x1423f9095: mul rcx
    rax = v4036;

    // 0x1423f9098: mov r8, rax
    r8 = v4040;

    // 0x1423f909b: mov rcx, rdx
    rcx = v4041;

    // 0x1423f909e: or rcx, r9
    rcx = v4032;

    // 0x1423f90ab: mov rax, rsi
    rax = v4023;

    // 0x1423f90ae: mul rdx
    rax = v4056;

    // 0x1423f90b1: mov r9, rax
    r9 = v4060;

    // 0x1423f90b4: mov r10, rdx
    r10 = v4061;

    // 0x1423f90c1: imul rax, rsi
    rax = v4069;

    // 0x1423f90c5: or r10, rax
    r10 = v4071;

    // 0x1423f90d2: imul r14, rsi
    r14 = v4082;

    // 0x1423f90e0: mov rax, rsi
    rax = v4023;

    // 0x1423f90e3: mul rdx
    rax = v4088;

    // 0x1423f90e6: or rdx, r14
    rdx = v4084;

    // 0x1423f9178: mov r12, qword ptr [rbp - 0x20]
    r12 = v2873;

    // 0x1423f9180: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3184;

    // 0x1423f9184: imul rdx, rdi
    rdx = v4251;

    // 0x1423f9188: mov r10, qword ptr [rbp - 0x10]
    r10 = v3461;

    // 0x1423f9192: mov r14, qword ptr [rbp - 0x70]
    r14 = v2803;

    // 0x1423f919c: imul rcx, rbx
    rcx = v4269;

    // 0x1423f91c6: sub r15, r11
    r15 = t1;

    // 0x1423f91c9: mov rcx, rdi
    rcx = v4253;

    // 0x1423f91cc: imul rcx, r15
    rcx = v4335;

    // 0x1423f91d7: sub rax, r11
    rax = t2;

    // 0x1423f91da: mov rdx, rax
    rdx = v4351;

    // 0x1423f91dd: sub rdx, rcx
    rdx = t3;

    // 0x1423f91e0: add rcx, r11
    rcx = t4;

    // 0x1423f91e3: imul rdx, rbx
    rdx = v4361;

    // 0x1423f9205: lea rsi, [rdx + r15]
    rsi = t5;

    // 0x1423f9209: add rdx, rax
    rdx = t6;

    // 0x1423f920c: imul rsi, rdi
    rsi = v4419;

    // 0x1423f9210: sub rdx, rsi
    rdx = t7;

    // 0x1423f9213: add rcx, r11
    rcx = t8;

    // 0x1423f9216: add rcx, rsi
    rcx = t9;

    // 0x1423f9219: imul rdx, rbx
    rdx = v4433;

    // 0x1423f921d: add rcx, rdx
    rcx = t10;

    // 0x1423f9255: lea rcx, [rsi + r15]
    rcx = t11;

    // 0x1423f9259: imul rcx, rdi
    rcx = v4519;

    // 0x1423f925d: lea r8, [rsi + rax]
    r8 = t12;

    // 0x1423f9261: sub r8, rcx
    r8 = t13;

    // 0x1423f9264: add rcx, rdx
    rcx = t14;

    // 0x1423f9267: add rcx, r11
    rcx = t15;

    // 0x1423f926a: imul r8, rbx
    r8 = v4527;

    // 0x1423f928d: lea r9, [r8 + r15]
    r9 = t16;

    // 0x1423f9291: add r8, rax
    r8 = t17;

    // 0x1423f9294: imul r9, rdi
    r9 = v4593;

    // 0x1423f9298: sub r8, r9
    r8 = t18;

    // 0x1423f929b: add rcx, r11
    rcx = t19;

    // 0x1423f929e: add rcx, r9
    rcx = t20;

    // 0x1423f92a1: imul r8, rbx
    r8 = v4607;

    // 0x1423f92a5: add rcx, r8
    rcx = t21;

    // 0x1423f92d1: add r15, rcx
    r15 = t22;

    // 0x1423f92d4: add rcx, rax
    rcx = t23;

    // 0x1423f92d7: add r9, r11
    r9 = t24;

    // 0x1423f92da: imul r15, rdi
    r15 = v4683;

    // 0x1423f92de: sub rcx, r15
    rcx = t25;

    // 0x1423f92e1: add r9, r15
    r9 = t26;

    // 0x1423f92e4: imul rcx, rbx
    rcx = v4711;

    // 0x1423f92e8: add r9, rcx
    r9 = t27;

    // 0x1423f92eb: mov r15, r12
    r15 = v4249;

    // 0x1423f92f5: imul rax, rdi
    rax = v4741;

    // 0x1423f92f9: mov r12, rdi
    r12 = v4253;

    // 0x1423f92ff: imul rsi, rbx
    rsi = v4757;

    // 0x1423f930d: mov rax, qword ptr [rbp - 0x28]
    rax = v3945;

    // 0x1423f931a: mov rax, qword ptr [rbp - 0x38]
    rax = v3958;

    // 0x1423f932a: mov rax, qword ptr [rbp - 0x30]
    rax = v3971;

    // 0x1423f9365: mov rdx, rcx
    rdx = v4894;

    // 0x1423f9375: mov rax, r14
    rax = v4277;

    // 0x1423f939f: mov r10, r15
    r10 = v4739;

    // 0x1423f93b2: imul r11, r12
    r11 = v4958;

    // 0x1423f93bc: mov r8, rdx
    r8 = v4896;

    // 0x1423f93c6: imul rdi, rdx
    rdi = v4929;

    // 0x1423f93da: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3266;

    // 0x1423f93de: imul r11, rdx
    r11 = v5013;

    // 0x1423f93ff: mov r10, rdi
    r10 = v5046;

    // 0x1423f9429: imul r10, r8
    r10 = v5094;

    // 0x1423f9443: imul rdi, r12
    rdi = v5086;

    // 0x1423f945a: imul r10, rdx
    r10 = v5144;

    // 0x1423f94a2: imul rdi, rdx
    rdi = v5238;

    // 0x1423f94dd: mov r13, qword ptr [rbp - 0x48]
    r13 = v3247;

    // 0x1423f94e1: imul r10, r13
    r10 = v5277;

    // 0x1423f94f9: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3344;

    // 0x1423f94fd: mov rbx, rdx
    rbx = v5338;

    // 0x1423f9507: mov rcx, rbx
    rcx = v5349;

    // 0x1423f950e: mov r12, rbx
    r12 = v5349;

    // 0x1423f9522: mov r15, rdx
    r15 = v5338;

    // 0x1423f952c: mov rcx, r15
    rcx = v5389;

    // 0x1423f9533: mov r10, r15
    r10 = v5389;

    // 0x1423f9555: mov rbx, rdx
    rbx = v5338;

    // 0x1423f955f: mov rcx, rbx
    rcx = v5451;

    // 0x1423f9566: mov r14, rbx
    r14 = v5451;

    // 0x1423f9584: mov rbx, rdx
    rbx = v5338;

    // 0x1423f958e: mov rcx, rbx
    rcx = v5509;

    // 0x1423f9595: mov r15, rbx
    r15 = v5509;

    // 0x1423f95d4: imul r11, r13
    r11 = v5595;

    // 0x1423f95d8: imul r8, r13
    r8 = v5202;

    // 0x1423f960a: mov r14, rdx
    r14 = v5338;

    // 0x1423f9614: mov rcx, r14
    rcx = v5677;

    // 0x1423f961b: mov r15, r14
    r15 = v5677;

    // 0x1423f9646: mov r12, rax
    r12 = v5738;

    // 0x1423f965a: mov r10, rdx
    r10 = v5338;

    // 0x1423f9664: mov rcx, r10
    rcx = v5769;

    // 0x1423f966b: mov rbx, r10
    rbx = v5769;

    // 0x1423f967f: mov r15, rdx
    r15 = v5338;

    // 0x1423f9689: mov rcx, r15
    rcx = v5809;

    // 0x1423f9690: mov rax, r15
    rax = v5809;

    // 0x1423f96ac: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2818;

    // 0x1423f96b0: mov r8, qword ptr [rbp - 0x98]
    r8 = v4896;

    // 0x1423f96c8: sub r10, r13
    r10 = v5886;

    // 0x1423f96cb: imul r10, rcx
    r10 = v5888;

    // 0x1423f96f5: mov r12, rdx
    r12 = v5338;

    // 0x1423f96f8: mov r14, rdx
    r14 = v5338;

    // 0x1423f9702: mov rcx, r14
    rcx = v5949;

    // 0x1423f9709: mov r15, r14
    r15 = v5949;

    // 0x1423f974f: mov r14, rdx
    r14 = v5338;

    // 0x1423f9759: mov rcx, r14
    rcx = v6057;

    // 0x1423f9760: mov r15, r14
    r15 = v6057;

    // 0x1423f976a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3880;

    // 0x1423f976e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4777;

    // 0x1423f97a4: mov rdi, rdx
    rdi = v6169;

    // 0x1423f97b1: mov rsi, r12
    rsi = v5938;

    // 0x1423f97bb: mov rcx, rsi
    rcx = v6184;

    // 0x1423f97c2: mov r9, rsi
    r9 = v6184;

    // 0x1423f97cc: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5576;

    // 0x1423f97d0: mov r15, qword ptr [r11 + rcx]
    r15 = v6086;

    // 0x1423f97d7: mov r11, rdi
    r11 = v6217;

    // 0x1423f97ef: add r10, r13
    r10 = v5896;

    // 0x1423f97f2: mov rax, r9
    rax = v6248;

    // 0x1423f9802: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2909;

    // 0x1423f9809: mov r8, r9
    r8 = v6286;

    // 0x1423f980c: xor r8, rsi
    r8 = v6284;

    // 0x1423f9813: mov rcx, r8
    rcx = v6297;

    // 0x1423f981a: mov rdi, r8
    rdi = v6297;

    // 0x1423f9842: mov r8, r9
    r8 = v6286;

    // 0x1423f9845: xor r8, rax
    r8 = v6347;

    // 0x1423f984c: mov rcx, r8
    rcx = v6358;

    // 0x1423f9853: mov rsi, r8
    rsi = v6358;

    // 0x1423f988b: mov r11, r9
    r11 = v6286;

    // 0x1423f988e: xor r11, rax
    r11 = v6438;

    // 0x1423f9895: mov rcx, r11
    rcx = v6449;

    // 0x1423f989c: mov rdi, r11
    rdi = v6449;

    // 0x1423f98a6: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5173;

    // 0x1423f98ad: mov rbx, qword ptr [rbp - 0x88]
    rbx = v5317;

    // 0x1423f98b4: mov r14, qword ptr [rbp - 0x78]
    r14 = v5607;

    // 0x1423f98d0: mov r11, r9
    r11 = v6286;

    // 0x1423f98d3: xor r11, rax
    r11 = v6513;

    // 0x1423f98da: mov rcx, r11
    rcx = v6524;

    // 0x1423f98e1: mov r14, r11
    r14 = v6524;

    // 0x1423f9928: mov rdi, rcx
    rdi = v6632;

    // 0x1423f992b: add rdx, r10
    rdx = v6266;

    // 0x1423f9938: mov rsi, r9
    rsi = v6286;

    // 0x1423f993b: xor rsi, rax
    rsi = v6644;

    // 0x1423f9942: mov rcx, rsi
    rcx = v6655;

    // 0x1423f9949: mov r12, rsi
    r12 = v6655;

    // 0x1423f9953: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3266;

    // 0x1423f9959: mov r9, qword ptr [rbp - 0x60]
    r9 = v3184;

    // 0x1423f997b: imul rax, rdi
    rax = v6722;

    // 0x1423f997f: mov r14, rdi
    r14 = v6686;

    // 0x1423f9986: mov rcx, r12
    rcx = v6713;

    // 0x1423f99b1: mov r11, qword ptr [rbp - 0x40]
    r11 = v3344;

    // 0x1423f99bc: mov rcx, r11
    rcx = v6804;

    // 0x1423f99c3: mov rdi, r11
    rdi = v6804;

    // 0x1423f99d3: mov rbx, rcx
    rbx = v6835;

    // 0x1423f99e4: imul rsi, r9
    rsi = v6767;

    // 0x1423f9a0d: imul rax, rdx
    rax = v6913;

    // 0x1423f9a11: mov r10, rdx
    r10 = v6921;

    // 0x1423f9a46: mov r13, rbx
    r13 = v6842;

    // 0x1423f9a4d: add rax, rdx
    rax = v6976;

    // 0x1423f9a54: mov r8, qword ptr [rbp - 0x68]
    r8 = v2818;

    // 0x1423f9a5d: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4864;

    // 0x1423f9a66: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3787;

    // 0x1423f9a6d: sub rdx, r15
    rdx = t28;

    // 0x1423f9a76: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6217;

    // 0x1423f9a7a: or rcx, rbx
    rcx = v7054;

    // 0x1423f9a84: mov rax, rdx
    rax = v7037;

    // 0x1423f9a87: mov rdi, rdx
    rdi = v7037;

    // 0x1423f9a8e: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3323;

    // 0x1423f9a95: sub rcx, r15
    rcx = t29;

    // 0x1423f9a98: sub rcx, rax
    rcx = v7084;

    // 0x1423f9a9b: imul rcx, r14
    rcx = v7092;

    // 0x1423f9a9f: lea rdx, [rax + r15]
    rdx = v6215;

    // 0x1423f9aa3: add rax, rcx
    rax = v7100;

    // 0x1423f9aa6: sub rdi, rax
    rdi = t30;

    // 0x1423f9aa9: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3344;

    // 0x1423f9aad: sub rsi, rdx
    rsi = t31;

    // 0x1423f9ab0: lea rax, [rdx + rcx]
    rax = t32;

    // 0x1423f9ab4: sub rsi, rcx
    rsi = t33;

    // 0x1423f9ab7: mov rcx, rdi
    rcx = v7114;

    // 0x1423f9aba: imul rcx, r9
    rcx = v7142;

    // 0x1423f9abe: add rax, rcx
    rax = t34;

    // 0x1423f9ac1: sub rsi, rcx
    rsi = t35;

    // 0x1423f9ac4: or r13, r10
    r13 = v6927;

    // 0x1423f9ace: imul rsi, r13
    rsi = v7156;

    // 0x1423f9ad2: add rsi, rax
    rsi = t36;

    // 0x1423f9ad9: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3800;

    // 0x1423f9ae0: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4211;

    // 0x1423f9aeb: mov rax, qword ptr [rbp - 0x50]
    rax = v4190;

    // 0x1423f9af6: add rdx, rsi
    rdx = v7209;

    // 0x1423f9af9: add rdx, qword ptr [rbp - 0x28]
    rdx = v4798;

    // 0x1423f9b10: imul ecx, dword ptr [rbp - 0x58]
    rcx = t37;

    // 0x1423f9b14: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3826;

    // 0x1423f9b1b: mov r11, qword ptr [rbp - 0x160]
    r11 = v3813;

    // 0x1423f9b22: sub r10, r11
    r10 = t38;

    // 0x1423f9b25: or rbx, qword ptr [rbp - 0x20]
    rbx = v5868;

    // 0x1423f9b2d: imul r10, rbx
    r10 = v7284;

    // 0x1423f9b31: add r11, r10
    r11 = t39;

    // 0x1423f9b39: mov rax, qword ptr [rbp - 0xc0]
    rax = v2909;

    // 0x1423f9b44: lea edi, [rcx + rax]
    rdi = t37;

    // 0x1423f9b47: and edi, esi
    rdi = t40;

    // 0x1423f9b4c: mov r14, rax
    r14 = v7324;

    // 0x1423f9b59: mov edx, ecx
    rdx = t37;

    // 0x1423f9b5b: shr edx, 0xe
    rdx = t41;

    // 0x1423f9b63: seta al
    rax = t42;

    // 0x1423f9b66: add edx, eax
    rdx = t43;

    // 0x1423f9b68: add r8d, edx
    r8 = t43;

    // 0x1423f9b6b: and esi, r8d
    rsi = t44;

    // 0x1423f9b6e: shl r8d, 0xe
    r8 = t45;

    // 0x1423f9b72: or r8d, edi
    r8 = t46;

    // 0x1423f9b7b: shr ecx, 0x1c
    rcx = t47;

    // 0x1423f9b7e: add cl, dil
    rcx = t48;

    // 0x1423f9b85: seta bl
    rbx = t49;

    // 0x1423f9b8e: sete dl
    rdx = t50;

    // 0x1423f9b91: and al, dl
    rax = t51;

    // 0x1423f9b93: or al, bl
    rax = t52;

    // 0x1423f9b95: add al, cl
    rax = t53;

    // 0x1423f9b97: movzx eax, al
    rax = t54;

    // 0x1423f9b9a: shl eax, 0x1c
    rax = t55;

    // 0x1423f9b9d: and r8d, 0xfffffff
    r8 = t56;

    // 0x1423f9ba4: or r8d, eax
    r8 = t57;

    // 0x1423f9ba7: mov rsi, r8
    rsi = v7520;

    // 0x1423f9baa: sub rsi, r11
    rsi = t58;

    // 0x1423f9bad: mov rbx, qword ptr [rbp - 0x78]
    rbx = v6686;

    // 0x1423f9bb1: imul rsi, rbx
    rsi = v7529;

    // 0x1423f9bb5: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3042;

    // 0x1423f9bc0: mov rax, qword ptr [rbp - 0x170]
    rax = v3893;

    // 0x1423f9bc7: add rcx, rax
    rcx = t59;

    // 0x1423f9bd1: sub rax, r11
    rax = t60;

    // 0x1423f9bd4: lea rcx, [r11 + rsi]
    rcx = t61;

    // 0x1423f9bd8: add r10, rsi
    r10 = t62;

    // 0x1423f9bdb: sub rax, rsi
    rax = t63;

    // 0x1423f9bde: neg r10
    r10 = t64;

    // 0x1423f9be1: mov r14, qword ptr [rbp - 0x60]
    r14 = v6695;

    // 0x1423f9be5: imul r10, r14
    r10 = v7600;

    // 0x1423f9be9: add rcx, r10
    rcx = t65;

    // 0x1423f9bec: sub rax, r10
    rax = t66;

    // 0x1423f9bef: mov r11, qword ptr [rbp - 0xa0]
    r11 = v7164;

    // 0x1423f9bf6: imul rax, r11
    rax = v7622;

    // 0x1423f9bfa: add rax, rcx
    rax = t67;

    // 0x1423f9c0b: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3826;

    // 0x1423f9c12: imul rdx, r10
    rdx = t68;

    // 0x1423f9c16: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5868;

    // 0x1423f9c1a: or rsi, qword ptr [rbp - 0xd0]
    rsi = v7654;

    // 0x1423f9c21: imul rsi, r10
    rsi = v7648;

    // 0x1423f9c2f: mov r9, rsi
    r9 = v7663;

    // 0x1423f9c32: imul r9, rdi
    r9 = t69;

    // 0x1423f9c36: add r9, rdx
    r9 = t70;

    // 0x1423f9c39: imul rsi, rcx
    rsi = t71;

    // 0x1423f9c47: imul rcx, r10
    rcx = t72;

    // 0x1423f9c4b: imul r10, rdi
    r10 = t73;

    // 0x1423f9c4f: add rcx, rsi
    rcx = t74;

    // 0x1423f9c52: add r10, rsi
    r10 = t75;

    // 0x1423f9c5a: add r9, rcx
    r9 = v7675;

    // 0x1423f9c5d: sub r10, rcx
    r10 = v7705;

    // 0x1423f9c60: mov rdi, r10
    rdi = v7725;

    // 0x1423f9c63: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3854;

    // 0x1423f9c6a: mov rdx, qword ptr [rbp - 0x150]
    rdx = v5046;

    // 0x1423f9c71: sub rdx, rcx
    rdx = t76;

    // 0x1423f9c74: imul rdx, qword ptr [rbp - 0x58]
    rdx = v7739;

    // 0x1423f9c79: add rcx, rdx
    rcx = t77;

    // 0x1423f9c7c: mov rsi, rdx
    rsi = v7747;

    // 0x1423f9c7f: sub r15, rcx
    r15 = t78;

    // 0x1423f9c82: imul r15, rbx
    r15 = v7761;

    // 0x1423f9c86: add rcx, r15
    rcx = t79;

    // 0x1423f9c89: mov rdx, rcx
    rdx = v7773;

    // 0x1423f9c8c: add r15, rsi
    r15 = t80;

    // 0x1423f9c8f: mov rcx, r11
    rcx = v7630;

    // 0x1423f9c92: mov r10, r14
    r10 = v7608;

    // 0x1423f9c98: neg r15
    r15 = t81;

    // 0x1423f9c9b: imul r15, rcx
    r15 = v7802;

    // 0x1423f9ca2: imul rdi, rcx
    rdi = v7733;

    // 0x1423f9ca6: add rdi, r9
    rdi = t82;

    // 0x1423f9ca9: add r15, rdx
    r15 = t83;

    // 0x1423f9cac: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2909;

    // 0x1423f9cb3: sub r8, rdx
    r8 = v7520;

    // 0x1423f9cb6: imul r8, rbx
    r8 = v7843;

    // 0x1423f9cba: mov r14, rbx
    r14 = v7537;

    // 0x1423f9ccb: sub rcx, r8
    rcx = t84;

    // 0x1423f9cce: mov rbx, r10
    rbx = v7793;

    // 0x1423f9cd1: imul rcx, r10
    rcx = v7863;

    // 0x1423f9cd5: add rcx, r8
    rcx = t85;

    // 0x1423f9cd8: add rdx, rcx
    rdx = v7877;

    // 0x1423f9cdb: neg rcx
    rcx = t86;

    // 0x1423f9cde: imul rcx, r11
    rcx = v7893;

    // 0x1423f9ce2: add rcx, rdx
    rcx = t87;

    // 0x1423f9ce5: mov rdx, qword ptr [rbp - 0x130]
    rdx = v6033;

    // 0x1423f9cf3: mov rsi, qword ptr [rbp - 0x128]
    rsi = v6135;

    // 0x1423f9cfd: or rsi, qword ptr [rbp - 0xd8]
    rsi = v7924;

    // 0x1423f9d0a: mov r10, r11
    r10 = v7630;

    // 0x1423f9d1a: imul rdx, rsi
    rdx = v7961;

    // 0x1423f9d2b: mov r8, qword ptr [rbp - 0x188]
    r8 = v3867;

    // 0x1423f9d32: imul rsi, r8
    rsi = v7977;

    // 0x1423f9d38: mov r9, qword ptr [rbp - 0x88]
    r9 = v6593;

    // 0x1423f9d46: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2673;

    // 0x1423f9d4d: mov r13, qword ptr [rbp - 0x18]
    r13 = v7001;

    // 0x1423f9d54: mov r11, qword ptr [rbp - 0x40]
    r11 = v7186;

    // 0x1423f9d5c: mov r11, qword ptr [rbp - 0x28]
    r11 = v7239;

    // 0x1423f9d64: mov r11, qword ptr [rbp - 0x50]
    r11 = v7215;

    // 0x1423f9d89: mov r15, r9
    r15 = v7999;

    // 0x1423f9d8f: mov rax, qword ptr [rbp - 0x80]
    rax = v6425;

    // 0x1423f9d95: or rax, qword ptr [rbp - 0x100]
    rax = v3296;

    // 0x1423f9d9c: or rax, rbx
    rax = v7871;

    // 0x1423f9d9f: or rax, r10
    rax = v8128;

    // 0x1423f9da2: imul rax, qword ptr [rbp - 0xc8]
    rax = v7555;

    // 0x1423f9daa: add rax, qword ptr [rbp - 0xf8]
    rax = t88;

    // 0x1423f9db8: mov rcx, qword ptr [rbp - 0x190]
    rcx = v3906;

    // 0x1423f9dbf: mov rsi, qword ptr [rbp - 0x168]
    rsi = v4169;

    // 0x1423f9dca: mov rax, qword ptr [rbp - 0xe8]
    rax = v4148;

    // 0x1423f9dd4: add rdx, rsi
    rdx = v8169;

    // 0x1423f9dd7: add rdx, qword ptr [rbp - 0x38]
    rdx = v4815;

    // 0x1423f9de9: mov rsi, r8
    rsi = v7977;

    // 0x1423f9dec: mov rdi, qword ptr [rbp - 0x198]
    rdi = v3919;

    // 0x1423f9df3: sub rdi, r8
    rdi = t89;

    // 0x1423f9df6: mov rax, qword ptr [rbp - 0xa8]
    rax = v7056;

    // 0x1423f9e0b: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2818;

    // 0x1423f9e12: add rsi, rax
    rsi = v8218;

    // 0x1423f9e15: mov r8, rax
    r8 = v8232;

    // 0x1423f9e18: sub rcx, rsi
    rcx = t90;

    // 0x1423f9e25: add rax, rcx
    rax = t91;

    // 0x1423f9e28: imul rax, r14
    rax = v8267;

    // 0x1423f9e2c: add r8, rax
    r8 = v8275;

    // 0x1423f9e2f: sub rdi, r8
    rdi = t92;

    // 0x1423f9e3f: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2803;

    // 0x1423f9e43: sub rdx, rsi
    rdx = t93;

    // 0x1423f9e46: add rdx, rcx
    rdx = t94;

    // 0x1423f9e49: imul rdi, rbx
    rdi = v8287;

    // 0x1423f9e4d: sub rdx, rax
    rdx = t95;

    // 0x1423f9e50: sub rdx, rdi
    rdx = t96;

    // 0x1423f9e5d: add rcx, rdx
    rcx = t97;

    // 0x1423f9e60: imul rcx, r10
    rcx = v8344;

    // 0x1423f9e64: add rax, rsi
    rax = t98;

    // 0x1423f9e67: add rax, rdi
    rax = t99;

    // 0x1423f9e6a: add rax, rcx
    rax = t100;

    // 0x1423f9e74: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3932;

    // 0x1423f9e7b: mov rsi, qword ptr [rbp - 0x180]
    rsi = v4127;

    // 0x1423f9e86: mov rax, qword ptr [rbp - 0xe0]
    rax = v4106;

    // 0x1423f9e90: add rdx, rsi
    rdx = v8395;

    // 0x1423f9e93: add rdx, qword ptr [rbp - 0x30]
    rdx = v4832;

    // 0x1423f9eb6: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5738;

    // 0x1423f9ec1: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6248;

    // 0x1423f9ec8: sub rdx, rax
    rdx = v8460;

    // 0x1423f9ed8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6217;

    // 0x1423f9ee0: sub r12, rax
    r12 = v6713;

    // 0x1423f9ee3: sub r12, rcx
    r12 = v8486;

    // 0x1423f9ef3: add rax, qword ptr [rbp - 0x108]
    rax = v3774;

    // 0x1423f9efa: imul rdx, rbx
    rdx = v8504;

    // 0x1423f9efe: add rax, rcx
    rax = v8512;

    // 0x1423f9f3e: add rdx, rcx
    rdx = v8573;

    // 0x1423f9f41: imul rdx, qword ptr [rbp - 0x20]
    rdx = v8575;

    // 0x1423f9f5a: sub rcx, rsi
    rcx = v8587;

    // 0x1423f9f6b: imul rdi, r14
    rdi = v8619;

    // 0x1423f9f7f: imul r9, rbx
    r9 = v8635;

    // 0x1423f9f93: imul r10, qword ptr [rbp - 0xb0]
    r10 = v8657;

    // 0x1423f9fa6: add rax, qword ptr [rbp - 0x110]
    rax = v3841;

    // 0x1423f9fb0: add rax, rsi
    rax = v8697;

    // 0x1423f9fbc: add rax, rcx
    rax = v8729;

    // 0x1423f9fd0: mov r12, r15
    r12 = v8108;

    // 0x1423f9fda: pop rbp
    rbp = v2057;

    // 0x14043db6e: mov rsp, r12
    rsp = v8763;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8014;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7636;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7825;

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
    r9 = v7833;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7905;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7979;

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
    rbx = v8146;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8372;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140043b58: mov rsi, r8
    rsi = v8797;

    // 0x140043b5b: mov rdi, rdx
    rdi = v8847;

    // 0x140043b5e: mov rbx, rcx
    rbx = v8791;

    // 0x140043b6b: mov rdx, rcx
    rdx = v8791;

    // 0x140043b6e: imul rdx, rax
    rdx = t101;

    // 0x140043b72: mov r15, rdx
    r15 = v9066;

    // 0x140043b75: shr r15, 0x20
    r15 = t102;

    // 0x140043b79: mov rcx, rdx
    rcx = v9066;

    // 0x140043b7c: shr rcx, 0x3c
    rcx = t103;

    // 0x140043b80: shr r15, cl
    r15 = t104;

    // 0x140043b83: movabs r12, 0x284e605932263a14
    r12 = 0x284e605932263a14;

    // 0x140043b8d: xor r15, rdx
    r15 = t105;

    // 0x140043b90: imul r15, rax
    r15 = t106;

    // 0x140043b94: xor r15, rbx
    r15 = t107;

    // 0x140043ba1: imul rax, r15
    rax = t108;

    // 0x140043baf: xor r8, rax
    r8 = t109;

    // 0x140043bb2: xor r13d, r13d
    r13 = 0x0;

    // 0x140043bb5: lea r14, [rsp + 0x30]
    r14 = 0x7fff001feec0;

    // 0x140043bba: mov rcx, r14
    rcx = v9137;

    // 0x14027c200: mov rax, rcx
    rax = v9139;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee00;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t110;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t111;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t112;
    *(uint8_t*)0x7fff001fee4e = t113;
    *(uint8_t*)0x7fff001fee4d = t114;
    *(uint8_t*)0x7fff001fee4c = t115;
    *(uint8_t*)0x7fff001fee4b = t116;
    *(uint8_t*)0x7fff001fee4a = t117;
    *(uint8_t*)0x7fff001fee49 = t118;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t119;
    *(uint8_t*)0x7fff001fee76 = t120;
    *(uint8_t*)0x7fff001fee75 = t121;
    *(uint8_t*)0x7fff001fee74 = t122;
    *(uint8_t*)0x7fff001fee73 = t123;
    *(uint8_t*)0x7fff001fee72 = t124;
    *(uint8_t*)0x7fff001fee71 = t125;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t126;
    *(uint8_t*)0x7fff001fee96 = t127;
    *(uint8_t*)0x7fff001fee95 = t128;
    *(uint8_t*)0x7fff001fee94 = t129;
    *(uint8_t*)0x7fff001fee93 = t130;
    *(uint8_t*)0x7fff001fee92 = t131;
    *(uint8_t*)0x7fff001fee91 = t132;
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
    *(uint8_t*)0x7fff001feecf = t133;
    *(uint8_t*)0x7fff001feece = t134;
    *(uint8_t*)0x7fff001feecd = t135;
    *(uint8_t*)0x7fff001feecc = t136;
    *(uint8_t*)0x7fff001feecb = t137;
    *(uint8_t*)0x7fff001feeca = t138;
    *(uint8_t*)0x7fff001feec9 = t139;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t140;
    *(uint8_t*)0x7fff001fee26 = t141;
    *(uint8_t*)0x7fff001fee25 = t142;
    *(uint8_t*)0x7fff001fee24 = t143;
    *(uint8_t*)0x7fff001fee23 = t144;
    *(uint8_t*)0x7fff001fee22 = t145;
    *(uint8_t*)0x7fff001fee21 = t146;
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
    *(uint8_t*)0x7fff001fef2f = t147;
    *(uint8_t*)0x7fff001fef2e = t148;
    *(uint8_t*)0x7fff001fef2d = t149;
    *(uint8_t*)0x7fff001fef2c = t150;
    *(uint8_t*)0x7fff001fef2b = t151;
    *(uint8_t*)0x7fff001fef2a = t152;
    *(uint8_t*)0x7fff001fef29 = t153;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t154;
    *(uint8_t*)0x7fff001fef3e = t155;
    *(uint8_t*)0x7fff001fef3d = t156;
    *(uint8_t*)0x7fff001fef3c = t157;
    *(uint8_t*)0x7fff001fef3b = t158;
    *(uint8_t*)0x7fff001fef3a = t159;
    *(uint8_t*)0x7fff001fef39 = t160;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t161;
    *(uint8_t*)0x7fff001fef46 = t162;
    *(uint8_t*)0x7fff001fef45 = t163;
    *(uint8_t*)0x7fff001fef44 = t164;
    *(uint8_t*)0x7fff001fef43 = t165;
    *(uint8_t*)0x7fff001fef42 = t166;
    *(uint8_t*)0x7fff001fef41 = t167;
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
    *(uint8_t*)0x7fff001fef67 = t168;
    *(uint8_t*)0x7fff001fef66 = t169;
    *(uint8_t*)0x7fff001fef65 = t170;
    *(uint8_t*)0x7fff001fef64 = t171;
    *(uint8_t*)0x7fff001fef63 = t172;
    *(uint8_t*)0x7fff001fef62 = t173;
    *(uint8_t*)0x7fff001fef61 = t174;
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t175;
    *(uint8_t*)0x7fff001fef96 = t176;
    *(uint8_t*)0x7fff001fef95 = t177;
    *(uint8_t*)0x7fff001fef94 = t178;
    *(uint8_t*)0x7fff001fef93 = t179;
    *(uint8_t*)0x7fff001fef92 = t180;
    *(uint8_t*)0x7fff001fef91 = t181;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t182;
    *(uint8_t*)0x7fff001fef9e = t183;
    *(uint8_t*)0x7fff001fef9d = t184;
    *(uint8_t*)0x7fff001fef9c = t185;
    *(uint8_t*)0x7fff001fef9b = t186;
    *(uint8_t*)0x7fff001fef9a = t187;
    *(uint8_t*)0x7fff001fef99 = t188;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t189;
    *(uint8_t*)0x7fff001fefb6 = t190;
    *(uint8_t*)0x7fff001fefb5 = t191;
    *(uint8_t*)0x7fff001fefb4 = t192;
    *(uint8_t*)0x7fff001fefb3 = t193;
    *(uint8_t*)0x7fff001fefb2 = t194;
    *(uint8_t*)0x7fff001fefb1 = t195;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140459589: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d154e7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d154f8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1423f8c45: push rbp
    *(uint8_t*)0x7fff001fee37 = t168;
    *(uint8_t*)0x7fff001fee36 = t169;
    *(uint8_t*)0x7fff001fee35 = t170;
    *(uint8_t*)0x7fff001fee34 = t171;
    *(uint8_t*)0x7fff001fee33 = t172;
    *(uint8_t*)0x7fff001fee32 = t173;
    *(uint8_t*)0x7fff001fee31 = t174;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1423f8c50: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x1423f8c5f: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v2803;

    // 0x1423f8cb5: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2873;

    // 0x1423f8d05: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2969;

    // 0x1423f8d16: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2909;

    // 0x1423f8d49: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v2965;

    // 0x1423f8d60: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3081;

    // 0x1423f8daf: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3184;

    // 0x1423f8db7: mov qword ptr [rbp - 0xc8], r12
    *(uint64_t*)0x7fff001fed68 = v3042;

    // 0x1423f8dcf: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0xfb;
    *(uint8_t*)0x7fff001fedce = 0x6b;
    *(uint8_t*)0x7fff001fedcd = 0x1b;
    *(uint8_t*)0x7fff001fedcc = 0x55;
    *(uint8_t*)0x7fff001fedcb = 0x8b;
    *(uint8_t*)0x7fff001fedca = 0x8a;
    *(uint8_t*)0x7fff001fedc9 = 0xc5;
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x1423f8dd3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x714230978eec7a8;

    // 0x1423f8de6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x31ade30d22d1fc52;

    // 0x1423f8dec: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3266;

    // 0x1423f8dfd: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x31ade30d22d1fc51;

    // 0x1423f8e07: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3296;

    // 0x1423f8e22: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0xda;
    *(uint8_t*)0x7fff001fed3e = 0x20;
    *(uint8_t*)0x7fff001fed3d = 0xec;
    *(uint8_t*)0x7fff001fed3c = 0xc7;
    *(uint8_t*)0x7fff001fed3b = 0xe;
    *(uint8_t*)0x7fff001fed3a = 0xe;
    *(uint8_t*)0x7fff001fed39 = 0x49;
    *(uint64_t*)0x7fff001fed38 = v3323;

    // 0x1423f8e9f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3461;

    // 0x1423f8ebd: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x425d4a1eda6296cc;

    // 0x1423f8ec3: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1423f8ed0: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v3344;

    // 0x1423f8ef9: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3448;

    // 0x1423f8f0a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb99c5e1b122a6e97;

    // 0x1423f8f11: mov byte ptr [rbp - 2], sil
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1423f8f4b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x769bd236c231b697;

    // 0x1423f8f52: mov byte ptr [rbp - 4], r10b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1423f8f5d: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v3247;

    // 0x1423f8f6e: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1423f8f9b: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xf0;
    *(uint8_t*)0x7fff001fed2e = 0xd5;
    *(uint8_t*)0x7fff001fed2d = 0xb9;
    *(uint8_t*)0x7fff001fed2c = 0x16;
    *(uint8_t*)0x7fff001fed2b = 0x17;
    *(uint8_t*)0x7fff001fed2a = 0xaf;
    *(uint8_t*)0x7fff001fed29 = 0xf1;
    *(uint64_t*)0x7fff001fed28 = v3774;

    // 0x1423f8fa6: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t196;
    *(uint8_t*)0x7fff001fed8e = t197;
    *(uint8_t*)0x7fff001fed8d = t198;
    *(uint8_t*)0x7fff001fed8c = t199;
    *(uint8_t*)0x7fff001fed8b = t200;
    *(uint8_t*)0x7fff001fed8a = t201;
    *(uint8_t*)0x7fff001fed89 = t202;
    *(uint64_t*)0x7fff001fed88 = v3787;

    // 0x1423f8fb1: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3800;

    // 0x1423f8fbc: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t203;
    *(uint8_t*)0x7fff001fecd6 = t204;
    *(uint8_t*)0x7fff001fecd5 = t205;
    *(uint8_t*)0x7fff001fecd4 = t206;
    *(uint8_t*)0x7fff001fecd3 = t207;
    *(uint8_t*)0x7fff001fecd2 = t208;
    *(uint8_t*)0x7fff001fecd1 = t209;
    *(uint64_t*)0x7fff001fecd0 = v3813;

    // 0x1423f8fc7: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t210;
    *(uint8_t*)0x7fff001fed46 = t211;
    *(uint8_t*)0x7fff001fed45 = t212;
    *(uint8_t*)0x7fff001fed44 = t213;
    *(uint8_t*)0x7fff001fed43 = t214;
    *(uint8_t*)0x7fff001fed42 = t215;
    *(uint8_t*)0x7fff001fed41 = t216;
    *(uint64_t*)0x7fff001fed40 = v3826;

    // 0x1423f8fdc: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v3841;

    // 0x1423f8fea: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t217;
    *(uint8_t*)0x7fff001fecbe = t218;
    *(uint8_t*)0x7fff001fecbd = t219;
    *(uint8_t*)0x7fff001fecbc = t220;
    *(uint8_t*)0x7fff001fecbb = t221;
    *(uint8_t*)0x7fff001fecba = t222;
    *(uint8_t*)0x7fff001fecb9 = t223;
    *(uint64_t*)0x7fff001fecb8 = v3854;

    // 0x1423f8ff8: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t224;
    *(uint8_t*)0x7fff001fecae = t225;
    *(uint8_t*)0x7fff001fecad = t226;
    *(uint8_t*)0x7fff001fecac = t227;
    *(uint8_t*)0x7fff001fecab = t228;
    *(uint8_t*)0x7fff001fecaa = t229;
    *(uint8_t*)0x7fff001feca9 = t230;
    *(uint64_t*)0x7fff001feca8 = v3867;

    // 0x1423f9006: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t231;
    *(uint8_t*)0x7fff001fedde = t232;
    *(uint8_t*)0x7fff001feddd = t233;
    *(uint8_t*)0x7fff001feddc = t234;
    *(uint8_t*)0x7fff001feddb = t235;
    *(uint8_t*)0x7fff001fedda = t236;
    *(uint8_t*)0x7fff001fedd9 = t237;
    *(uint64_t*)0x7fff001fedd8 = v3880;

    // 0x1423f9011: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t238;
    *(uint8_t*)0x7fff001fecc6 = t239;
    *(uint8_t*)0x7fff001fecc5 = t240;
    *(uint8_t*)0x7fff001fecc4 = t241;
    *(uint8_t*)0x7fff001fecc3 = t242;
    *(uint8_t*)0x7fff001fecc2 = t243;
    *(uint8_t*)0x7fff001fecc1 = t244;
    *(uint64_t*)0x7fff001fecc0 = v3893;

    // 0x1423f901f: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3906;

    // 0x1423f902d: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t245;
    *(uint8_t*)0x7fff001fec9e = t246;
    *(uint8_t*)0x7fff001fec9d = t247;
    *(uint8_t*)0x7fff001fec9c = t248;
    *(uint8_t*)0x7fff001fec9b = t249;
    *(uint8_t*)0x7fff001fec9a = t250;
    *(uint8_t*)0x7fff001fec99 = t251;
    *(uint64_t*)0x7fff001fec98 = v3919;

    // 0x1423f903b: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3932;

    // 0x1423f9046: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3945;

    // 0x1423f9051: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3958;

    // 0x1423f905c: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3971;

    // 0x1423f90f6: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4106;

    // 0x1423f910a: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4127;

    // 0x1423f911e: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4148;

    // 0x1423f9132: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4169;

    // 0x1423f9146: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4190;

    // 0x1423f9157: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4211;

    // 0x1423f91bc: mov dword ptr [rdx + rax], ecx
    *(uint32_t*)0x7fff001fed10 = 0x91c98bba;

    // 0x1423f9309: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4777;

    // 0x1423f9316: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4798;

    // 0x1423f9326: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4815;

    // 0x1423f9336: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4832;

    // 0x1423f9346: cmp r13, rax
    *(bytes<0>*)<sym> = 0x713c74d61e824c31;

    // 0x1423f934c: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4864;

    // 0x1423f935f: cmp r13, rax
    *(bytes<0>*)<sym> = 0x713c74d61e824c32;

    // 0x1423f93bf: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v4896;

    // 0x1423f9402: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0xae;
    *(uint8_t*)0x7fff001fece6 = 0x66;
    *(uint8_t*)0x7fff001fece5 = 0xc3;
    *(uint8_t*)0x7fff001fece4 = 0x85;
    *(uint8_t*)0x7fff001fece3 = 0xa8;
    *(uint8_t*)0x7fff001fece2 = 0x94;
    *(uint8_t*)0x7fff001fece1 = 0x45;
    *(uint64_t*)0x7fff001fece0 = v5046;

    // 0x1423f9461: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v5173;

    // 0x1423f94e8: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v5317;

    // 0x1423f95cd: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5576;

    // 0x1423f95dc: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v5607;

    // 0x1423f95e3: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0xe6;
    *(uint8_t*)0x7fff001fecee = 0xb;
    *(uint8_t*)0x7fff001feced = 0x1;
    *(uint8_t*)0x7fff001fecec = 0xda;
    *(uint8_t*)0x7fff001feceb = 0x44;
    *(uint8_t*)0x7fff001fecea = 0x97;
    *(uint8_t*)0x7fff001fece9 = 0xdc;
    *(uint64_t*)0x7fff001fece8 = v5622;

    // 0x1423f9639: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xcc89769b5087a3e;

    // 0x1423f9649: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5738;

    // 0x1423f96ba: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5868;

    // 0x1423f96e4: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5923;

    // 0x1423f971d: movups xmmword ptr [rcx + r9], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x1423f973e: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6033;

    // 0x1423f9772: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001fed17 = t252;
    *(uint8_t*)0x7fff001fed16 = t253;
    *(uint8_t*)0x7fff001fed15 = t254;
    *(uint8_t*)0x7fff001fed14 = t255;
    *(uint8_t*)0x7fff001fed13 = t256;
    *(uint8_t*)0x7fff001fed12 = t257;
    *(uint8_t*)0x7fff001fed11 = t258;
    *(uint64_t*)0x7fff001fed10 = v6086;

    // 0x1423f9792: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6135;

    // 0x1423f97da: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6217;

    // 0x1423f97e8: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x9;
    *(uint8_t*)0x7fff001fed9e = 0xbf;
    *(uint8_t*)0x7fff001fed9d = 0x4e;
    *(uint8_t*)0x7fff001fed9c = 0xaa;
    *(uint8_t*)0x7fff001fed9b = 0x5e;
    *(uint8_t*)0x7fff001fed9a = 0xfa;
    *(uint8_t*)0x7fff001fed99 = 0x3c;
    *(uint64_t*)0x7fff001fed98 = v6248;

    // 0x1423f987d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6425;

    // 0x1423f98b8: mov qword ptr [r14 + rcx], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x4;
    *(uint8_t*)0x7fff001ff009 = 0x3b;
    *(uint64_t*)0x7fff001ff008 = v6480;

    // 0x1423f98f8: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xf3;
    *(uint8_t*)0x7fff001feda6 = 0xac;
    *(uint8_t*)0x7fff001feda5 = 0xf1;
    *(uint8_t*)0x7fff001feda4 = 0xb;
    *(uint8_t*)0x7fff001feda3 = 0x7;
    *(uint8_t*)0x7fff001feda2 = 0x11;
    *(uint8_t*)0x7fff001feda1 = 0x86;
    *(uint64_t*)0x7fff001feda0 = v6555;

    // 0x1423f9916: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x9b;
    *(uint8_t*)0x7fff001fedae = 0x10;
    *(uint8_t*)0x7fff001fedad = 0xe1;
    *(uint8_t*)0x7fff001fedac = 0xbe;
    *(uint8_t*)0x7fff001fedab = 0x49;
    *(uint8_t*)0x7fff001fedaa = 0x97;
    *(uint8_t*)0x7fff001feda9 = 0xd4;
    *(uint64_t*)0x7fff001feda8 = v6593;

    // 0x1423f9982: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6686;

    // 0x1423f99e8: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6695;

    // 0x1423f9a14: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6921;

    // 0x1423f9a49: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6842;

    // 0x1423f9a50: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7001;

    // 0x1423f9a7d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7056;

    // 0x1423f9ac7: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7164;

    // 0x1423f9ad5: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t259;
    *(uint8_t*)0x7fff001fedf6 = t260;
    *(uint8_t*)0x7fff001fedf5 = t261;
    *(uint8_t*)0x7fff001fedf4 = t262;
    *(uint8_t*)0x7fff001fedf3 = t263;
    *(uint8_t*)0x7fff001fedf2 = t264;
    *(uint8_t*)0x7fff001fedf1 = t265;
    *(uint64_t*)0x7fff001fedf0 = v7186;

    // 0x1423f9af2: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7215;

    // 0x1423f9afd: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v7239;

    // 0x1423f9b10: imul ecx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t266;

    // 0x1423f9b29: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7292;

    // 0x1423f9b47: and edi, esi
    *(bytes<0>*)<sym> = t267;

    // 0x1423f9b5b: shr edx, 0xe
    *(bytes<0>*)<sym> = t268;

    // 0x1423f9b60: cmp bx, di
    *(bytes<0>*)<sym> = t269;

    // 0x1423f9b66: add edx, eax
    *(bytes<0>*)<sym> = t270;

    // 0x1423f9b6b: and esi, r8d
    *(bytes<0>*)<sym> = t271;

    // 0x1423f9b6e: shl r8d, 0xe
    *(bytes<0>*)<sym> = t272;

    // 0x1423f9b72: or r8d, edi
    *(bytes<0>*)<sym> = t273;

    // 0x1423f9b7b: shr ecx, 0x1c
    *(bytes<0>*)<sym> = t274;

    // 0x1423f9b81: cmp r9w, si
    *(bytes<0>*)<sym> = t275;

    // 0x1423f9b88: test edx, 0x3fff
    *(bytes<0>*)<sym> = t276;

    // 0x1423f9b97: movzx eax, al
    *(bytes<0>*)<sym> = t277;
    *(bytes<0>*)<sym> = t278;

    // 0x1423f9b9a: shl eax, 0x1c
    *(bytes<0>*)<sym> = t279;

    // 0x1423f9b9d: and r8d, 0xfffffff
    *(bytes<0>*)<sym> = t280;

    // 0x1423f9ba4: or r8d, eax
    *(bytes<0>*)<sym> = t281;

    // 0x1423f9bca: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t282;
    *(uint8_t*)0x7fff001fed6e = t283;
    *(uint8_t*)0x7fff001fed6d = t284;
    *(uint8_t*)0x7fff001fed6c = t285;
    *(uint8_t*)0x7fff001fed6b = t286;
    *(uint8_t*)0x7fff001fed6a = t287;
    *(uint8_t*)0x7fff001fed69 = t288;
    *(uint64_t*)0x7fff001fed68 = v7555;

    // 0x1423f9d51: mov qword ptr [r9], r13
    *(uint64_t*)0x7fff001fee40 = v8001;

    // 0x1423f9d58: mov qword ptr [r9 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t289;
    *(uint8_t*)0x7fff001fee4e = t290;
    *(uint8_t*)0x7fff001fee4d = t291;
    *(uint8_t*)0x7fff001fee4c = t292;
    *(uint8_t*)0x7fff001fee4b = t293;
    *(uint8_t*)0x7fff001fee4a = t294;
    *(uint8_t*)0x7fff001fee49 = t295;
    *(uint64_t*)0x7fff001fee48 = v8014;

    // 0x1423f9d60: mov qword ptr [r9 + 0x18], r11
    *(uint64_t*)0x7fff001fee58 = v8027;

    // 0x1423f9d68: mov qword ptr [r9 + 0x10], r11
    *(uint64_t*)0x7fff001fee50 = v8040;

    // 0x1423f9d6c: mov qword ptr [r9 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t296;
    *(uint8_t*)0x7fff001fee76 = t297;
    *(uint8_t*)0x7fff001fee75 = t298;
    *(uint8_t*)0x7fff001fee74 = t299;
    *(uint8_t*)0x7fff001fee73 = t300;
    *(uint8_t*)0x7fff001fee72 = t301;
    *(uint8_t*)0x7fff001fee71 = t302;
    *(uint64_t*)0x7fff001fee70 = v7636;

    // 0x1423f9d70: mov qword ptr [r9 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t303;
    *(uint8_t*)0x7fff001fee96 = t304;
    *(uint8_t*)0x7fff001fee95 = t305;
    *(uint8_t*)0x7fff001fee94 = t306;
    *(uint8_t*)0x7fff001fee93 = t307;
    *(uint8_t*)0x7fff001fee92 = t308;
    *(uint8_t*)0x7fff001fee91 = t309;
    *(uint64_t*)0x7fff001fee90 = v7825;

    // 0x1423f9d74: mov qword ptr [r9 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t310;
    *(uint8_t*)0x7fff001fef2e = t311;
    *(uint8_t*)0x7fff001fef2d = t312;
    *(uint8_t*)0x7fff001fef2c = t313;
    *(uint8_t*)0x7fff001fef2b = t314;
    *(uint8_t*)0x7fff001fef2a = t315;
    *(uint8_t*)0x7fff001fef29 = t316;
    *(uint64_t*)0x7fff001fef28 = v7833;

    // 0x1423f9d7b: mov qword ptr [r9 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t317;
    *(uint8_t*)0x7fff001fef36 = t318;
    *(uint8_t*)0x7fff001fef35 = t319;
    *(uint8_t*)0x7fff001fef34 = t320;
    *(uint8_t*)0x7fff001fef33 = t321;
    *(uint8_t*)0x7fff001fef32 = t322;
    *(uint8_t*)0x7fff001fef31 = t323;
    *(uint64_t*)0x7fff001fef30 = v7905;

    // 0x1423f9d82: mov qword ptr [r9 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t324;
    *(uint8_t*)0x7fff001fef3e = t325;
    *(uint8_t*)0x7fff001fef3d = t326;
    *(uint8_t*)0x7fff001fef3c = t327;
    *(uint8_t*)0x7fff001fef3b = t328;
    *(uint8_t*)0x7fff001fef3a = t329;
    *(uint8_t*)0x7fff001fef39 = t330;
    *(uint64_t*)0x7fff001fef38 = v7979;

    // 0x1423f9db1: mov qword ptr [r9 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t331;
    *(uint8_t*)0x7fff001fef96 = t332;
    *(uint8_t*)0x7fff001fef95 = t333;
    *(uint8_t*)0x7fff001fef94 = t334;
    *(uint8_t*)0x7fff001fef93 = t335;
    *(uint8_t*)0x7fff001fef92 = t336;
    *(uint8_t*)0x7fff001fef91 = t337;
    *(uint64_t*)0x7fff001fef90 = v8146;

    // 0x1423f9ddb: mov qword ptr [r9 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v8175;

    // 0x1423f9de2: mov qword ptr [r9 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v8188;

    // 0x1423f9e6d: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t338;
    *(uint8_t*)0x7fff001fefb6 = t339;
    *(uint8_t*)0x7fff001fefb5 = t340;
    *(uint8_t*)0x7fff001fefb4 = t341;
    *(uint8_t*)0x7fff001fefb3 = t342;
    *(uint8_t*)0x7fff001fefb2 = t343;
    *(uint8_t*)0x7fff001fefb1 = t344;
    *(uint64_t*)0x7fff001fefb0 = v8372;

    // 0x1423f9e97: mov qword ptr [r9 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v8414;

    // 0x1423f9e9e: mov qword ptr [r9 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v8401;

    // 0x1423f9f11: mov qword ptr [r9 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8542;

    // 0x14043db71: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xdb;
    *(uint64_t*)0x7fff001fee38 = 0x14043db76;

    // 0x14043db7e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xdb;
    *(uint64_t*)0x7fff001feff8 = 0x14043db82;

    // 0x140043b16: push r15
    *(uint8_t*)0x7fff001feff7 = t345;
    *(uint8_t*)0x7fff001feff6 = t346;
    *(uint8_t*)0x7fff001feff5 = t347;
    *(uint8_t*)0x7fff001feff4 = t348;
    *(uint8_t*)0x7fff001feff3 = t349;
    *(uint8_t*)0x7fff001feff2 = t350;
    *(uint8_t*)0x7fff001feff1 = t351;
    *(uint64_t*)0x7fff001feff0 = v8827;

    // 0x140043b18: push r14
    *(uint8_t*)0x7fff001fefef = t352;
    *(uint8_t*)0x7fff001fefee = t353;
    *(uint8_t*)0x7fff001fefed = t354;
    *(uint8_t*)0x7fff001fefec = t355;
    *(uint8_t*)0x7fff001fefeb = t356;
    *(uint8_t*)0x7fff001fefea = t357;
    *(uint8_t*)0x7fff001fefe9 = t358;
    *(uint64_t*)0x7fff001fefe8 = v8803;

    // 0x140043b1a: push r13
    *(uint8_t*)0x7fff001fefe7 = t359;
    *(uint8_t*)0x7fff001fefe6 = t360;
    *(uint8_t*)0x7fff001fefe5 = t361;
    *(uint8_t*)0x7fff001fefe4 = t362;
    *(uint8_t*)0x7fff001fefe3 = t363;
    *(uint8_t*)0x7fff001fefe2 = t364;
    *(uint8_t*)0x7fff001fefe1 = t365;
    *(uint64_t*)0x7fff001fefe0 = v8825;

    // 0x140043b1c: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8801;

    // 0x140043b1e: push rsi
    *(uint8_t*)0x7fff001fefd7 = t366;
    *(uint8_t*)0x7fff001fefd6 = t367;
    *(uint8_t*)0x7fff001fefd5 = t368;
    *(uint8_t*)0x7fff001fefd4 = t369;
    *(uint8_t*)0x7fff001fefd3 = t370;
    *(uint8_t*)0x7fff001fefd2 = t371;
    *(uint8_t*)0x7fff001fefd1 = t372;
    *(uint64_t*)0x7fff001fefd0 = v8811;

    // 0x140043b1f: push rdi
    *(uint8_t*)0x7fff001fefcf = t373;
    *(uint8_t*)0x7fff001fefce = t374;
    *(uint8_t*)0x7fff001fefcd = t375;
    *(uint8_t*)0x7fff001fefcc = t376;
    *(uint8_t*)0x7fff001fefcb = t377;
    *(uint8_t*)0x7fff001fefca = t378;
    *(uint8_t*)0x7fff001fefc9 = t379;
    *(uint64_t*)0x7fff001fefc8 = v8843;

    // 0x140043b20: push rbx
    *(uint8_t*)0x7fff001fefc7 = t380;
    *(uint8_t*)0x7fff001fefc6 = t381;
    *(uint8_t*)0x7fff001fefc5 = t382;
    *(uint8_t*)0x7fff001fefc4 = t383;
    *(uint8_t*)0x7fff001fefc3 = t384;
    *(uint8_t*)0x7fff001fefc2 = t385;
    *(uint8_t*)0x7fff001fefc1 = t386;
    *(uint64_t*)0x7fff001fefc0 = v8841;

    // 0x140043b28: movdqa xmmword ptr [rsp + 0x120], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x140043b32: movdqa xmmword ptr [rsp + 0x110], xmm9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x140043b3c: movdqa xmmword ptr [rsp + 0x100], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x140043b46: movdqa xmmword ptr [rsp + 0xf0], xmm7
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

    // 0x140043b4f: movdqa xmmword ptr [rsp + 0xe0], xmm6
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

    // 0x140043bbf: call 0x14027c200
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x4;
    *(uint8_t*)0x7fff001fee89 = 0x3b;
    *(uint64_t*)0x7fff001fee88 = 0x140043bc4;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t387;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t388;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee87 = t389;
    *(uint8_t*)0x7fff001fee86 = t390;
    *(uint8_t*)0x7fff001fee85 = t391;
    *(uint8_t*)0x7fff001fee84 = t392;
    *(uint8_t*)0x7fff001fee83 = t393;
    *(uint8_t*)0x7fff001fee82 = t394;
    *(uint8_t*)0x7fff001fee81 = t395;
    *(uint64_t*)0x7fff001fee80 = v9058;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x1;
    *(uint8_t*)0x7fff001fee7b = 0x40;
    *(uint8_t*)0x7fff001fee7a = 0x27;
    *(uint8_t*)0x7fff001fee79 = 0xc3;
    *(uint64_t*)0x7fff001fee78 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee77 = 0x1;
    *(uint8_t*)0x7fff001fee76 = 0x1;
    *(uint8_t*)0x7fff001fee75 = 0x1;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x1;
    *(uint8_t*)0x7fff001fee72 = 0x1;
    *(uint8_t*)0x7fff001fee71 = 0x1;
    *(uint64_t*)0x7fff001fee70 = v9164;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee6f = t396;
    *(uint8_t*)0x7fff001fee6e = t397;
    *(uint8_t*)0x7fff001fee6d = t398;
    *(uint8_t*)0x7fff001fee6c = t399;
    *(uint8_t*)0x7fff001fee6b = t400;
    *(uint8_t*)0x7fff001fee6a = t401;
    *(uint8_t*)0x7fff001fee69 = t402;
    *(uint64_t*)0x7fff001fee68 = v9123;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v9166;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x7f;
    *(uint8_t*)0x7fff001fee5c = 0xff;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x1f;
    *(uint8_t*)0x7fff001fee59 = 0xee;
    *(uint64_t*)0x7fff001fee58 = v9139;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x7f;
    *(uint8_t*)0x7fff001fee54 = 0xff;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x1f;
    *(uint8_t*)0x7fff001fee51 = 0xee;
    *(uint64_t*)0x7fff001fee50 = v9160;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x27;
    *(uint8_t*)0x7fff001fee19 = 0xc3;
    *(uint64_t*)0x7fff001fee18 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee17 = t403;
    *(uint8_t*)0x7fff001fee16 = t404;
    *(uint8_t*)0x7fff001fee15 = t405;
    *(uint8_t*)0x7fff001fee14 = t406;
    *(uint8_t*)0x7fff001fee13 = t407;
    *(uint8_t*)0x7fff001fee12 = t408;
    *(uint8_t*)0x7fff001fee11 = t409;
    *(uint64_t*)0x7fff001fee10 = v9060;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x3;
    *(uint8_t*)0x7fff001fee01 = 0x6;
    *(uint32_t*)0x7fff001fee00 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee07 = 0x2;
    *(uint8_t*)0x7fff001fee06 = 0x10;
    *(uint8_t*)0x7fff001fee05 = 0x8;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee0b = 0x7f;
    *(uint8_t*)0x7fff001fee0a = 0xba;
    *(uint8_t*)0x7fff001fee09 = 0xe3;
    *(uint32_t*)0x7fff001fee08 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee0f = 0xbf;
    *(uint8_t*)0x7fff001fee0e = 0xeb;
    *(uint8_t*)0x7fff001fee0d = 0xfb;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint32_t*)0x7fff001fee0c = 0xbfebfbff;
```
