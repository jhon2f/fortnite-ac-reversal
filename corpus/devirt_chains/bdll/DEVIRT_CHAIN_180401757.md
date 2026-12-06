# Devirtualized pseudocode — chain bdll_180401757

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180401757` |
| seed | `0x24491b735114ffd3` |
| insns_emulated | `955` |
| expected_insns | `863` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 851 |
| raw mem_writes | 1106 |
| stmts after lifting | 1957 |
| constant-only writes before fold | 1204 |
| constant-only writes after fold  | 1204 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 588 |
| CSE duplicate RHS avoided | 7 |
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
    t1 = (v2865 - v2846)
    t2 = (v3366 - v2952)
    t3 = (v3974 - v3034)
    t4 = (v3976 - v3938)
    t5 = (v4005 - v4001)
    t6 = (v4021 + v4013)
    t7 = (v3938 + v3034)
    t8 = (v4044 + v4001)
    t9 = (v4052 + v4060)
   t10 = (v5369 ^ v5365)
   t11 = (v5371 * v5365)
   t12 = (v5382 >> 0x3c)
   t13 = (v5391 >> 0x20)
   t14 = (v5393 >> (zext<64>(extract<7:0>(v5384)) & 0x3f))
   t15 = (v5400 ^ v5378)
   t16 = (v5417 * v5365)
   t17 = (v5430 ^ v5428)
   t18 = (v5432 * v5428)
   t19 = (v5443 >> 0x3c)
   t20 = (v5452 >> 0x20)
   t21 = (v5454 >> (zext<64>(extract<7:0>(v5445)) & 0x3f))
   t22 = (v5461 ^ v5439)
   t23 = (v5468 * v5428)
   t24 = (v5475 ^ v5424)
   t25 = (v5486 ^ v5479)
   t26 = (v5497 ^ v5495)
   t27 = (v5499 * v5495)
   t28 = (v5510 >> 0x3c)
   t29 = (v5519 >> 0x20)
   t30 = (v5521 >> (zext<64>(extract<7:0>(v5512)) & 0x3f))
   t31 = (v5528 ^ v5506)
   t32 = (v5535 * v5495)
   t33 = (v5542 ^ v5424)
   t34 = (v5555 ^ v5553)
   t35 = (v5557 * v5553)
   t36 = (v5568 >> 0x3c)
   t37 = (v5577 >> 0x20)
   t38 = (v5579 >> (zext<64>(extract<7:0>(v5570)) & 0x3f))
   t39 = (v5593 ^ v5546)
   t40 = (v5595 | v5488)
   t41 = (v5586 ^ v5564)
   t42 = (v5609 * v5553)
   t43 = (v5616 ^ v5424)
   t44 = (v5627 ^ v5620)
   t45 = (v5629 | v5602)
   t46 = concat(0x0, ((v5709 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v5730)
   t48 = (v5367 ^ v5738)
   t49 = (v5740 * v5738)
   t50 = (v5751 >> 0x3c)
   t51 = (v5760 >> 0x20)
   t52 = (v5762 >> (zext<64>(extract<7:0>(v5753)) & 0x3f))
   t53 = (v5769 ^ v5747)
   t54 = (v5776 * v5738)
   t55 = (v5783 ^ v5424)
   t56 = (v5787 - v4943)
   t57 = (v5794 - v5669)
   t58 = (v5810 - v5693)
   t59 = (v5826 + v5818)
   t60 = (v5828 * v5731)
   t61 = (v5854 + v5862)
   t62 = (v5909 - v5911)
   t63 = (v5964 - v5956)
   t64 = (v5913 - v5982)
   t65 = (v6167 * v5731)
   t66 = (v6179 | v5691)
   t67 = (v6188 - v5974)
   t68 = (v6190 - v5978)
   t69 = (v5978 + v5974)
   t70 = (v6220 * v6181)
   t71 = (v6228 + v6236)
   t72 = (v6321 - v6303)
   t73 = (v6323 - v6294)
   t74 = (v6339 + v6331)
   t75 = (v6349 - v6351)
   t76 = (v6341 * v6374)
   t77 = (v6392 + v6313)
   t78 = (v6313 - v6351)
   t79 = (v6351 + v6424)
   t80 = (v6440 - v6424)
   t81 = -(v6462)
   t82 = (v6470 * v6181)
   t83 = (v6478 + v6454)
   t84 = (v6501 - v6503)
   t85 = (v6505 + v6513)
   t86 = (v6515 - v6543)
   t87 = (v6636 - v6632)
   t88 = (v6684 * v6181)
   t89 = (v6716 + v6724)
   t90 = (v6747 - v2967)
   t91 = (v6749 - v6553)
   t92 = (v6767 + v6765)
   t93 = (v6769 * v6374)
   t94 = (v6586 + v6777)
   t95 = (v6800 - v6802)
   t96 = (v6826 - v6818)
   t97 = (v6804 - v6840)
   t98 = (v6858 - v6836)
   t99 = (v6836 + v6818)
  t100 = (v6886 * v6181)
  t101 = (v6894 + v6902)
  t102 = (v6986 | v6181)
  t103 = (v7015 * v7000)
  t104 = (v7035 + v7023)
  t105 = (v7131 + v6175)
  t106 = (v7147 + v7139)
  t107 = (v7149 + v5866)
  t108 = (v7313 * v7311)
  t109 = (v7319 >> 0x20)
  t110 = (v7328 >> 0x3c)
  t111 = (v7321 >> (zext<64>(extract<7:0>(v7330)) & 0x3f))
  t112 = (v7337 ^ v7315)
  t113 = (v7344 * v7311)
  t114 = (v7351 ^ v7309)
  t115 = (v7362 * v7355)
  t116 = (v7368 ^ v7364)
  t117 = (v7355 * v7385)
  t118 = (v7391 ^ v7387)
  t119 = (v7410 * v7307)
  t120 = extract<127:64>((zext<?>(v7410) * zext<?>(v7307)))
  t121 = extract<63:0>(bvudiv(concat(v7413, v7412), zext<?>(v7199)))
  t122 = extract<63:0>(bvurem(concat(v7413, v7412), zext<?>(v7199)))
  t123 = extract<63:56>(v2059)
  t124 = extract<55:48>(v2059)
  t125 = extract<47:40>(v2059)
  t126 = extract<39:32>(v2059)
  t127 = extract<31:24>(v2059)
  t128 = extract<23:16>(v2059)
  t129 = extract<15:8>(v2059)
  t130 = extract<63:56>(v2050)
  t131 = extract<55:48>(v2050)
  t132 = extract<47:40>(v2050)
  t133 = extract<39:32>(v2050)
  t134 = extract<31:24>(v2050)
  t135 = extract<23:16>(v2050)
  t136 = extract<15:8>(v2050)
  t137 = extract<63:56>(v2056)
  t138 = extract<55:48>(v2056)
  t139 = extract<47:40>(v2056)
  t140 = extract<39:32>(v2056)
  t141 = extract<31:24>(v2056)
  t142 = extract<23:16>(v2056)
  t143 = extract<15:8>(v2056)
  t144 = extract<63:56>(v2048)
  t145 = extract<55:48>(v2048)
  t146 = extract<47:40>(v2048)
  t147 = extract<39:32>(v2048)
  t148 = extract<31:24>(v2048)
  t149 = extract<23:16>(v2048)
  t150 = extract<15:8>(v2048)
  t151 = extract<63:56>(v2049)
  t152 = extract<55:48>(v2049)
  t153 = extract<47:40>(v2049)
  t154 = extract<39:32>(v2049)
  t155 = extract<31:24>(v2049)
  t156 = extract<23:16>(v2049)
  t157 = extract<15:8>(v2049)
  t158 = extract<63:56>(v2055)
  t159 = extract<55:48>(v2055)
  t160 = extract<47:40>(v2055)
  t161 = extract<39:32>(v2055)
  t162 = extract<31:24>(v2055)
  t163 = extract<23:16>(v2055)
  t164 = extract<15:8>(v2055)
  t165 = extract<63:56>(v2054)
  t166 = extract<55:48>(v2054)
  t167 = extract<47:40>(v2054)
  t168 = extract<39:32>(v2054)
  t169 = extract<31:24>(v2054)
  t170 = extract<23:16>(v2054)
  t171 = extract<15:8>(v2054)
  t172 = extract<63:56>(v2051)
  t173 = extract<55:48>(v2051)
  t174 = extract<47:40>(v2051)
  t175 = extract<39:32>(v2051)
  t176 = extract<31:24>(v2051)
  t177 = extract<23:16>(v2051)
  t178 = extract<15:8>(v2051)
  t179 = extract<63:56>(v2247)
  t180 = extract<55:48>(v2247)
  t181 = extract<47:40>(v2247)
  t182 = extract<39:32>(v2247)
  t183 = extract<31:24>(v2247)
  t184 = extract<23:16>(v2247)
  t185 = extract<15:8>(v2247)
  t186 = extract<63:56>(v2058)
  t187 = extract<55:48>(v2058)
  t188 = extract<47:40>(v2058)
  t189 = extract<39:32>(v2058)
  t190 = extract<31:24>(v2058)
  t191 = extract<23:16>(v2058)
  t192 = extract<15:8>(v2058)
  t193 = extract<63:56>(v2053)
  t194 = extract<55:48>(v2053)
  t195 = extract<47:40>(v2053)
  t196 = extract<39:32>(v2053)
  t197 = extract<31:24>(v2053)
  t198 = extract<23:16>(v2053)
  t199 = extract<15:8>(v2053)
  t200 = extract<63:56>(v2057)
  t201 = extract<55:48>(v2057)
  t202 = extract<47:40>(v2057)
  t203 = extract<39:32>(v2057)
  t204 = extract<31:24>(v2057)
  t205 = extract<23:16>(v2057)
  t206 = extract<15:8>(v2057)
  t207 = extract<63:56>(v2805)
  t208 = extract<55:48>(v2805)
  t209 = extract<47:40>(v2805)
  t210 = extract<39:32>(v2805)
  t211 = extract<31:24>(v2805)
  t212 = extract<23:16>(v2805)
  t213 = extract<15:8>(v2805)
  t214 = extract<63:56>(v2818)
  t215 = extract<55:48>(v2818)
  t216 = extract<47:40>(v2818)
  t217 = extract<39:32>(v2818)
  t218 = extract<31:24>(v2818)
  t219 = extract<23:16>(v2818)
  t220 = extract<15:8>(v2818)
  t221 = extract<63:56>(v2833)
  t222 = extract<55:48>(v2833)
  t223 = extract<47:40>(v2833)
  t224 = extract<39:32>(v2833)
  t225 = extract<31:24>(v2833)
  t226 = extract<23:16>(v2833)
  t227 = extract<15:8>(v2833)
  t228 = extract<63:56>(v2846)
  t229 = extract<55:48>(v2846)
  t230 = extract<47:40>(v2846)
  t231 = extract<39:32>(v2846)
  t232 = extract<31:24>(v2846)
  t233 = extract<23:16>(v2846)
  t234 = extract<15:8>(v2846)
  t235 = extract<63:56>(v2935)
  t236 = extract<55:48>(v2935)
  t237 = extract<47:40>(v2935)
  t238 = extract<39:32>(v2935)
  t239 = extract<31:24>(v2935)
  t240 = extract<23:16>(v2935)
  t241 = extract<15:8>(v2935)
  t242 = extract<63:56>(v2954)
  t243 = extract<55:48>(v2954)
  t244 = extract<47:40>(v2954)
  t245 = extract<39:32>(v2954)
  t246 = extract<31:24>(v2954)
  t247 = extract<23:16>(v2954)
  t248 = extract<15:8>(v2954)
  t249 = extract<63:56>(v2980)
  t250 = extract<55:48>(v2980)
  t251 = extract<47:40>(v2980)
  t252 = extract<39:32>(v2980)
  t253 = extract<31:24>(v2980)
  t254 = extract<23:16>(v2980)
  t255 = extract<15:8>(v2980)
  t256 = extract<63:56>(v3006)
  t257 = extract<55:48>(v3006)
  t258 = extract<47:40>(v3006)
  t259 = extract<39:32>(v3006)
  t260 = extract<31:24>(v3006)
  t261 = extract<23:16>(v3006)
  t262 = extract<15:8>(v3006)
  t263 = extract<63:56>(v3019)
  t264 = extract<55:48>(v3019)
  t265 = extract<47:40>(v3019)
  t266 = extract<39:32>(v3019)
  t267 = extract<31:24>(v3019)
  t268 = extract<23:16>(v3019)
  t269 = extract<15:8>(v3019)
  t270 = extract<63:56>(v2952)
  t271 = extract<55:48>(v2952)
  t272 = extract<47:40>(v2952)
  t273 = extract<39:32>(v2952)
  t274 = extract<31:24>(v2952)
  t275 = extract<23:16>(v2952)
  t276 = extract<15:8>(v2952)
  t277 = (extract<31:0>(v5728) & 0x1)
  t278 = extract<63:56>(v5866)
  t279 = extract<55:48>(v5866)
  t280 = extract<47:40>(v5866)
  t281 = extract<39:32>(v5866)
  t282 = extract<31:24>(v5866)
  t283 = extract<23:16>(v5866)
  t284 = extract<15:8>(v5866)
  t285 = extract<63:56>(v5874)
  t286 = extract<55:48>(v5874)
  t287 = extract<47:40>(v5874)
  t288 = extract<39:32>(v5874)
  t289 = extract<31:24>(v5874)
  t290 = extract<23:16>(v5874)
  t291 = extract<15:8>(v5874)
  t292 = extract<63:56>(v6240)
  t293 = extract<55:48>(v6240)
  t294 = extract<47:40>(v6240)
  t295 = extract<39:32>(v6240)
  t296 = extract<31:24>(v6240)
  t297 = extract<23:16>(v6240)
  t298 = extract<15:8>(v6240)
  t299 = extract<63:56>(v6374)
  t300 = extract<55:48>(v6374)
  t301 = extract<47:40>(v6374)
  t302 = extract<39:32>(v6374)
  t303 = extract<31:24>(v6374)
  t304 = extract<23:16>(v6374)
  t305 = extract<15:8>(v6374)
  t306 = extract<63:56>(v6482)
  t307 = extract<55:48>(v6482)
  t308 = extract<47:40>(v6482)
  t309 = extract<39:32>(v6482)
  t310 = extract<31:24>(v6482)
  t311 = extract<23:16>(v6482)
  t312 = extract<15:8>(v6482)
  t313 = extract<63:56>(v6728)
  t314 = extract<55:48>(v6728)
  t315 = extract<47:40>(v6728)
  t316 = extract<39:32>(v6728)
  t317 = extract<31:24>(v6728)
  t318 = extract<23:16>(v6728)
  t319 = extract<15:8>(v6728)
  t320 = extract<63:56>(v6781)
  t321 = extract<55:48>(v6781)
  t322 = extract<47:40>(v6781)
  t323 = extract<39:32>(v6781)
  t324 = extract<31:24>(v6781)
  t325 = extract<23:16>(v6781)
  t326 = extract<15:8>(v6781)
  t327 = extract<63:56>(v6906)
  t328 = extract<55:48>(v6906)
  t329 = extract<47:40>(v6906)
  t330 = extract<39:32>(v6906)
  t331 = extract<31:24>(v6906)
  t332 = extract<23:16>(v6906)
  t333 = extract<15:8>(v6906)
  t334 = extract<63:56>(v6396)
  t335 = extract<55:48>(v6396)
  t336 = extract<47:40>(v6396)
  t337 = extract<39:32>(v6396)
  t338 = extract<31:24>(v6396)
  t339 = extract<23:16>(v6396)
  t340 = extract<15:8>(v6396)
  t341 = extract<63:56>(v7043)
  t342 = extract<55:48>(v7043)
  t343 = extract<47:40>(v7043)
  t344 = extract<39:32>(v7043)
  t345 = extract<31:24>(v7043)
  t346 = extract<23:16>(v7043)
  t347 = extract<15:8>(v7043)
  t348 = extract<63:56>(v7235)
  t349 = extract<55:48>(v7235)
  t350 = extract<47:40>(v7235)
  t351 = extract<39:32>(v7235)
  t352 = extract<31:24>(v7235)
  t353 = extract<23:16>(v7235)
  t354 = extract<15:8>(v7235)
  t355 = extract<63:56>(v7193)
  t356 = extract<55:48>(v7193)
  t357 = extract<47:40>(v7193)
  t358 = extract<39:32>(v7193)
  t359 = extract<31:24>(v7193)
  t360 = extract<23:16>(v7193)
  t361 = extract<15:8>(v7193)
  t362 = extract<63:56>(v7227)
  t363 = extract<55:48>(v7227)
  t364 = extract<47:40>(v7227)
  t365 = extract<39:32>(v7227)
  t366 = extract<31:24>(v7227)
  t367 = extract<23:16>(v7227)
  t368 = extract<15:8>(v7227)
  t369 = (v7221 & v7370)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181453b20: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f851f2: mov rbp, rsp
    rbp = v2770;

    // 0x180f851fc: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180f85204: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180f85210: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180f85219: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2234;

    // 0x180f8521e: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180f8522a: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x180f85232: mov rdi, r12
    rdi = v2673;

    // 0x180f8523c: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x180f85248: mov rax, r15
    rax = v2863;

    // 0x180f8524b: sub rax, r8
    rax = t1;

    // 0x180f8527d: mov rcx, qword ptr [rdi + 0x80]
    rcx = v2049;

    // 0x180f8528b: imul rax, rdx
    rax = v2867;

    // 0x180f8528f: mov r14, qword ptr [rdi + 0xa0]
    r14 = v2055;

    // 0x180f85296: mov rcx, qword ptr [rdi + 0xb8]
    rcx = v2054;

    // 0x180f852a1: mov rcx, qword ptr [rdi + 0xc0]
    rcx = v2398;

    // 0x180f852ac: mov rcx, qword ptr [rdi + 0xc8]
    rcx = v2051;

    // 0x180f852c8: mov rcx, qword ptr [rdi + 0x120]
    rcx = v2058;

    // 0x180f852d3: mov rcx, qword ptr [rdi + 0x138]
    rcx = v2053;

    // 0x180f852e1: mov rsi, qword ptr [rdi + 0x170]
    rsi = v2411;

    // 0x180f852e8: mov rcx, qword ptr [rdi + 0x178]
    rcx = v2057;

    // 0x180f852fd: mov r9, r13
    r9 = v3036;

    // 0x180f8530a: mov rax, r13
    rax = v3036;

    // 0x180f8531b: or rax, rdi
    rax = v3051;

    // 0x180f8534f: mov r10, r13
    r10 = v3036;

    // 0x180f85362: or r10, r9
    r10 = v3132;

    // 0x180f8536c: mov r8, r15
    r8 = v2863;

    // 0x180f85372: add rax, r10
    rax = v3090;

    // 0x180f85375: sub r8, r10
    r8 = v3192;

    // 0x180f853b2: imul r11, rdi
    r11 = v3244;

    // 0x180f853b9: imul r8, rdx
    r8 = v3208;

    // 0x180f853ff: imul r9, rdi
    r9 = v3336;

    // 0x180f85406: mov rax, r15
    rax = v2863;

    // 0x180f85410: sub rax, r14
    rax = t2;

    // 0x180f85413: imul rax, rdx
    rax = v3379;

    // 0x180f85445: imul r9, rdi
    r9 = v3430;

    // 0x180f85449: mov r8, r15
    r8 = v2863;

    // 0x180f85468: imul r10, rdx
    r10 = v3470;

    // 0x180f8548c: mov r14, r9
    r14 = v3508;

    // 0x180f854a3: mov r11, r9
    r11 = v3547;

    // 0x180f854d7: imul r8, rdi
    r8 = v3596;

    // 0x180f854fb: mov r10, r11
    r10 = v3555;

    // 0x180f854fe: imul r10, rdi
    r10 = v3643;

    // 0x180f85519: imul r9, rdx
    r9 = v3635;

    // 0x180f8556c: imul r10, r15
    r10 = v3741;

    // 0x180f8559d: mov rax, rsi
    rax = v3032;

    // 0x180f855a3: mov r11, r10
    r11 = v3790;

    // 0x180f855c1: imul r9, rdi
    r9 = v3816;

    // 0x180f855c5: mov rax, r10
    rax = v3849;

    // 0x180f855cb: imul rax, rdx
    rax = v3874;

    // 0x180f85625: mov r8, r14
    r8 = v3972;

    // 0x180f85628: sub r8, rcx
    r8 = t3;

    // 0x180f8562b: mov r10, rdx
    r10 = v2933;

    // 0x180f85632: imul r10, r8
    r10 = v3976;

    // 0x180f85636: imul r9, rdi
    r9 = v3964;

    // 0x180f8563a: sub r8, rax
    r8 = t4;

    // 0x180f8563d: sub r8, r9
    r8 = t5;

    // 0x180f8564a: add r11, r8
    r11 = t6;

    // 0x180f8564d: mov r8, qword ptr [r10 + rcx]
    r8 = v3670;

    // 0x180f85658: add rax, rcx
    rax = t7;

    // 0x180f8565b: add rax, r9
    rax = t8;

    // 0x180f8565e: imul r11, rdx
    r11 = v4023;

    // 0x180f85662: add rax, r11
    rax = t9;

    // 0x180f8566f: mov rcx, qword ptr [rcx + rax]
    rcx = v3670;

    // 0x180f85680: mov r8, rbx
    r8 = v2831;

    // 0x180f85693: mov r10, rcx
    r10 = v4074;

    // 0x180f85696: mov r11, rcx
    r11 = v4074;

    // 0x180f856a0: mov rcx, r10
    rcx = v4116;

    // 0x180f856a7: mov r9, r10
    r9 = v4116;

    // 0x180f856cf: mov r10, r11
    r10 = v4107;

    // 0x180f856d2: mov r14, r11
    r14 = v4107;

    // 0x180f856dc: mov rcx, r10
    rcx = v4179;

    // 0x180f856e3: mov r8, r10
    r8 = v4179;

    // 0x180f85701: mov rbx, r14
    rbx = v4170;

    // 0x180f8570b: mov rcx, rbx
    rcx = v4237;

    // 0x180f85712: mov r10, rbx
    r10 = v4237;

    // 0x180f8573d: mov r11, r14
    r11 = v4170;

    // 0x180f8574b: mov rcx, r11
    rcx = v4316;

    // 0x180f85752: mov rbx, r11
    rbx = v4316;

    // 0x180f85780: imul rdx, r15
    rdx = v4147;

    // 0x180f8579a: mov r10, r14
    r10 = v4170;

    // 0x180f857a4: mov rcx, r10
    rcx = v4423;

    // 0x180f857ab: mov r11, r10
    r11 = v4423;

    // 0x180f857d6: mov rdx, rcx
    rdx = v4484;

    // 0x180f857e7: mov r8, r13
    r8 = v3036;

    // 0x180f857ea: xor r8, r10
    r8 = v4504;

    // 0x180f857f1: mov rcx, r8
    rcx = v4515;

    // 0x180f857f8: mov r9, r8
    r9 = v4515;

    // 0x180f8580f: mov rbx, r13
    rbx = v3036;

    // 0x180f85812: xor rbx, r11
    rbx = v4551;

    // 0x180f85819: mov rcx, rbx
    rcx = v4562;

    // 0x180f85820: mov r8, rbx
    r8 = v4562;

    // 0x180f85842: mov r11, r13
    r11 = v3036;

    // 0x180f85845: xor r11, r10
    r11 = v4613;

    // 0x180f8584c: mov rcx, r11
    rcx = v4624;

    // 0x180f85853: mov rbx, r11
    rbx = v4624;

    // 0x180f85894: sub r9, rax
    r9 = v4702;

    // 0x180f8589f: imul r9, r11
    r9 = v4704;

    // 0x180f858b3: mov r11, r13
    r11 = v3036;

    // 0x180f858b6: xor r11, r10
    r11 = v4738;

    // 0x180f858bd: mov rcx, r11
    rcx = v4749;

    // 0x180f858c4: mov r14, r11
    r14 = v4749;

    // 0x180f858ee: mov rdx, rdi
    rdx = v4820;

    // 0x180f858fb: xor r13, rdi
    r13 = v4824;

    // 0x180f85902: mov rcx, r13
    rcx = v4833;

    // 0x180f85909: mov r11, r13
    r11 = v4833;

    // 0x180f8592d: add r9, rax
    r9 = v4725;

    // 0x180f85930: mov rax, r11
    rax = v4893;

    // 0x180f85947: add r13, r9
    r13 = v4911;

    // 0x180f85954: mov r8, rsi
    r8 = v3032;

    // 0x180f85957: xor r8, rax
    r8 = v4951;

    // 0x180f8595e: mov rcx, r8
    rcx = v4962;

    // 0x180f85965: mov rdi, r8
    rdi = v4962;

    // 0x180f85979: mov r10, rsi
    r10 = v3032;

    // 0x180f8597c: xor r10, r9
    r10 = v4991;

    // 0x180f85983: mov rcx, r10
    rcx = v5002;

    // 0x180f8598a: mov r11, r10
    r11 = v5002;

    // 0x180f859bc: mov r9, rsi
    r9 = v3032;

    // 0x180f859bf: xor r9, rax
    r9 = v5069;

    // 0x180f859c6: mov rcx, r9
    rcx = v5080;

    // 0x180f859cd: mov r10, r9
    r10 = v5080;

    // 0x180f859ee: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2933;

    // 0x180f85a0b: imul r9, rax
    r9 = v5149;

    // 0x180f85a0f: mov r14, r9
    r14 = v5170;

    // 0x180f85a22: mov r9, rsi
    r9 = v3032;

    // 0x180f85a25: xor r9, r8
    r9 = v5185;

    // 0x180f85a2c: mov rcx, r9
    rcx = v5196;

    // 0x180f85a33: mov r10, r9
    r10 = v5196;

    // 0x180f85a5b: mov r9, rdx
    r9 = v5267;

    // 0x180f85a68: xor rsi, rdx
    rsi = v5271;

    // 0x180f85a6f: mov rcx, rsi
    rcx = v5280;

    // 0x180f85a76: mov r8, rsi
    r8 = v5280;

    // 0x180f85a86: mov rbx, r9
    rbx = v5311;

    // 0x180f85aa7: mov rax, qword ptr [rbp - 0x60]
    rax = v2954;

    // 0x180f85aab: mov r9, rax
    r9 = v5367;

    // 0x180f85aae: xor r9, rdi
    r9 = t10;

    // 0x180f85ab1: imul r9, rdi
    r9 = t11;

    // 0x180f85ab5: mov rcx, r9
    rcx = v5378;

    // 0x180f85ab8: shr rcx, 0x3c
    rcx = t12;

    // 0x180f85abc: mov rsi, r9
    rsi = v5378;

    // 0x180f85abf: shr rsi, 0x20
    rsi = t13;

    // 0x180f85ac3: shr rsi, cl
    rsi = t14;

    // 0x180f85ad3: xor rsi, r9
    rsi = t15;

    // 0x180f85ad6: imul rsi, rdi
    rsi = t16;

    // 0x180f85ae4: mov r8, rax
    r8 = v5367;

    // 0x180f85ae7: xor r8, rdi
    r8 = t17;

    // 0x180f85aea: imul r8, rdi
    r8 = t18;

    // 0x180f85aee: mov rcx, r8
    rcx = v5439;

    // 0x180f85af1: shr rcx, 0x3c
    rcx = t19;

    // 0x180f85af5: mov r9, r8
    r9 = v5439;

    // 0x180f85af8: shr r9, 0x20
    r9 = t20;

    // 0x180f85afc: shr r9, cl
    r9 = t21;

    // 0x180f85aff: xor r9, r8
    r9 = t22;

    // 0x180f85b02: imul r9, rdi
    r9 = t23;

    // 0x180f85b06: xor r9, rsi
    r9 = t24;

    // 0x180f85b13: xor rdi, r9
    rdi = t25;

    // 0x180f85b20: mov r10, rax
    r10 = v5367;

    // 0x180f85b23: xor r10, r9
    r10 = t26;

    // 0x180f85b26: imul r10, r9
    r10 = t27;

    // 0x180f85b2a: mov rcx, r10
    rcx = v5506;

    // 0x180f85b2d: shr rcx, 0x3c
    rcx = t28;

    // 0x180f85b31: mov r8, r10
    r8 = v5506;

    // 0x180f85b34: shr r8, 0x20
    r8 = t29;

    // 0x180f85b38: shr r8, cl
    r8 = t30;

    // 0x180f85b3b: xor r8, r10
    r8 = t31;

    // 0x180f85b3e: imul r8, r9
    r8 = t32;

    // 0x180f85b42: xor r8, rsi
    r8 = t33;

    // 0x180f85b4f: mov r10, rax
    r10 = v5367;

    // 0x180f85b52: xor r10, r9
    r10 = t34;

    // 0x180f85b55: imul r10, r9
    r10 = t35;

    // 0x180f85b59: mov rcx, r10
    rcx = v5564;

    // 0x180f85b5c: shr rcx, 0x3c
    rcx = t36;

    // 0x180f85b60: mov r11, r10
    r11 = v5564;

    // 0x180f85b63: shr r11, 0x20
    r11 = t37;

    // 0x180f85b67: shr r11, cl
    r11 = t38;

    // 0x180f85b74: xor rcx, r8
    rcx = t39;

    // 0x180f85b77: or rcx, rdi
    rcx = t40;

    // 0x180f85b7a: xor r11, r10
    r11 = t41;

    // 0x180f85b7d: imul r11, r9
    r11 = t42;

    // 0x180f85b81: xor r11, rsi
    r11 = t43;

    // 0x180f85b8e: xor r10, r11
    r10 = t44;

    // 0x180f85ba9: mov r12, r14
    r12 = v5174;

    // 0x180f85bac: lea r8, [r14 + rdx]
    r8 = v5174;

    // 0x180f85bc4: imul r9, r14
    r9 = v5683;

    // 0x180f85bcb: or r10, rcx
    r10 = t45;

    // 0x180f85bd2: mov r10, qword ptr [rbp - 0x18]
    r10 = v4381;

    // 0x180f85bde: sete r11b
    r11 = t46;

    // 0x180f85be2: and r11d, r15d
    r11 = t47;

    // 0x180f85bef: xor rax, r10
    rax = t48;

    // 0x180f85bf2: imul rax, r10
    rax = t49;

    // 0x180f85bf6: mov rcx, rax
    rcx = v5747;

    // 0x180f85bf9: shr rcx, 0x3c
    rcx = t50;

    // 0x180f85bfd: mov r15, rax
    r15 = v5747;

    // 0x180f85c00: shr r15, 0x20
    r15 = t51;

    // 0x180f85c04: shr r15, cl
    r15 = t52;

    // 0x180f85c07: xor r15, rax
    r15 = t53;

    // 0x180f85c0a: imul r15, r10
    r15 = t54;

    // 0x180f85c0e: xor r15, rsi
    r15 = t55;

    // 0x180f85c11: sub r15, r13
    r15 = t56;

    // 0x180f85c14: sub r15, r12
    r15 = t57;

    // 0x180f85c17: sub r15, rdx
    r15 = v5802;

    // 0x180f85c1a: sub r15, r9
    r15 = t58;

    // 0x180f85c27: add rax, r15
    rax = t59;

    // 0x180f85c3e: imul rax, r11
    rax = t60;

    // 0x180f85c42: add rcx, rax
    rcx = t61;

    // 0x180f85c45: mov r15, rcx
    r15 = v5866;

    // 0x180f85c5c: mov rcx, qword ptr [rbp - 8]
    rcx = v2818;

    // 0x180f85c60: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4170;

    // 0x180f85c64: sub rcx, rsi
    rcx = t62;

    // 0x180f85c6a: mov r10, qword ptr [rbp - 0x40]
    r10 = v4484;

    // 0x180f85c71: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4864;

    // 0x180f85c7f: add rsi, rax
    rsi = v5911;

    // 0x180f85c82: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3006;

    // 0x180f85c86: sub rdi, rsi
    rdi = t63;

    // 0x180f85c89: mov r9, rsi
    r9 = v5956;

    // 0x180f85c8c: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5157;

    // 0x180f85c90: imul rdi, rbx
    rdi = v5966;

    // 0x180f85c94: add rax, rdi
    rax = v5978;

    // 0x180f85c97: sub rcx, rax
    rcx = t64;

    // 0x180f85cb2: add rax, r8
    rax = v6004;

    // 0x180f85cb5: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4712;

    // 0x180f85cb9: imul rax, rsi
    rax = v6006;

    // 0x180f85cd9: sub r8, rax
    r8 = v6031;

    // 0x180f85ce9: mov r10, rbx
    r10 = v5976;

    // 0x180f85cec: imul rax, rbx
    rax = v6074;

    // 0x180f85d04: mov r13, qword ptr [rbp - 0x10]
    r13 = v5311;

    // 0x180f85d13: sub r8, rax
    r8 = v6099;

    // 0x180f85d23: imul rax, r14
    rax = v6144;

    // 0x180f85d31: imul r8, r11
    r8 = t65;

    // 0x180f85d35: mov rbx, r11
    rbx = v5731;

    // 0x180f85d38: or rbx, r14
    rbx = t66;

    // 0x180f85d3b: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2954;

    // 0x180f85d3f: sub rdx, r9
    rdx = t67;

    // 0x180f85d42: sub rdx, rdi
    rdx = t68;

    // 0x180f85d45: add rdi, r9
    rdi = t69;

    // 0x180f85d48: mov rax, rcx
    rax = v5990;

    // 0x180f85d4f: sub rdx, rax
    rdx = v6198;

    // 0x180f85d52: add rdi, rax
    rdi = v6206;

    // 0x180f85d55: imul rdx, rbx
    rdx = t70;

    // 0x180f85d59: add rdi, rdx
    rdi = t71;

    // 0x180f85d5c: mov r14, qword ptr [rbp - 0xf8]
    r14 = v2673;

    // 0x180f85d6a: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5889;

    // 0x180f85d74: mov rax, qword ptr [rbp - 0x50]
    rax = v2903;

    // 0x180f85d78: or rax, rcx
    rax = v6274;

    // 0x180f85d85: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2861;

    // 0x180f85d99: mov r12, qword ptr [rbp - 0x68]
    r12 = v2967;

    // 0x180f85da3: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2846;

    // 0x180f85daa: sub rdi, r12
    rdi = t72;

    // 0x180f85dad: sub rdi, rcx
    rdi = t73;

    // 0x180f85dba: add r11, rdi
    r11 = t74;

    // 0x180f85dbd: mov rdx, qword ptr [rbp - 0x120]
    rdx = v2833;

    // 0x180f85dc4: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3019;

    // 0x180f85dcb: sub rdx, rdi
    rdx = t75;

    // 0x180f85dce: mov rcx, qword ptr [rbp - 8]
    rcx = v5934;

    // 0x180f85dd6: or rax, r13
    rax = v6117;

    // 0x180f85dd9: or rax, rbx
    rax = v6181;

    // 0x180f85de0: imul r11, rax
    r11 = t76;

    // 0x180f85de4: add r11, r15
    r11 = t77;

    // 0x180f85de7: sub r15, rdi
    r15 = t78;

    // 0x180f85dea: sub r15, rcx
    r15 = v6404;

    // 0x180f85ded: imul r15, r10
    r15 = v6412;

    // 0x180f85df1: add r15, rcx
    r15 = v6420;

    // 0x180f85df4: add rdi, r15
    rdi = t79;

    // 0x180f85df7: mov rax, rdx
    rax = v6353;

    // 0x180f85dfa: sub rax, r15
    rax = t80;

    // 0x180f85e01: add rdi, rax
    rdi = v6432;

    // 0x180f85e04: add rax, r15
    rax = v6424;

    // 0x180f85e07: neg rax
    rax = t81;

    // 0x180f85e0a: imul rax, rbx
    rax = t82;

    // 0x180f85e0e: add rax, rdi
    rax = t83;

    // 0x180f85e15: mov r15, qword ptr [rbp - 0x118]
    r15 = v2935;

    // 0x180f85e1c: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3508;

    // 0x180f85e23: sub r15, r10
    r15 = t84;

    // 0x180f85e30: add r15, rcx
    r15 = t85;

    // 0x180f85e33: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4484;

    // 0x180f85e3b: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3547;

    // 0x180f85e42: sub rdx, rcx
    rdx = v6529;

    // 0x180f85e45: imul rdx, qword ptr [rbp - 0x48]
    rdx = v6531;

    // 0x180f85e4a: add rdx, rcx
    rdx = v6539;

    // 0x180f85e5a: sub r15, rdx
    r15 = t86;

    // 0x180f85e5d: mov rdi, r15
    rdi = v6560;

    // 0x180f85e7c: sub rcx, rdi
    rcx = v6594;

    // 0x180f85e8c: mov rax, qword ptr [rbp - 0x18]
    rax = v5715;

    // 0x180f85e93: mov r10, qword ptr [rbp - 0x58]
    r10 = v5157;

    // 0x180f85e97: imul rsi, r10
    rsi = v6612;

    // 0x180f85e9b: sub r15, rdi
    r15 = v6560;

    // 0x180f85e9e: sub r15, rsi
    r15 = t87;

    // 0x180f85ea5: sub rax, rdi
    rax = v6622;

    // 0x180f85eab: sub rax, r15
    rax = v6664;

    // 0x180f85eae: mov rcx, r15
    rcx = v6652;

    // 0x180f85ec5: add rdx, rdi
    rdx = v6692;

    // 0x180f85ecb: add rdx, rcx
    rdx = v6708;

    // 0x180f85ece: imul rax, rbx
    rax = t88;

    // 0x180f85ed2: add rdx, rax
    rdx = t89;

    // 0x180f85edc: mov rax, qword ptr [rbp - 0xf0]
    rax = v2952;

    // 0x180f85ee3: sub rax, qword ptr [rbp - 0x68]
    rax = t90;

    // 0x180f85ee7: sub rax, r9
    rax = t91;

    // 0x180f85eea: mov rcx, rax
    rcx = v6757;

    // 0x180f85ef7: add rax, rcx
    rax = t92;

    // 0x180f85efa: imul rax, qword ptr [rbp - 0x50]
    rax = t93;

    // 0x180f85eff: add r12, rax
    r12 = t94;

    // 0x180f85f09: mov rdx, qword ptr [rbp - 0x128]
    rdx = v2980;

    // 0x180f85f10: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4031;

    // 0x180f85f17: sub rdx, rsi
    rdx = t95;

    // 0x180f85f1a: mov rcx, qword ptr [rbp - 8]
    rcx = v5934;

    // 0x180f85f22: add rsi, rcx
    rsi = v6802;

    // 0x180f85f25: mov rax, qword ptr [rbp - 0x138]
    rax = v2805;

    // 0x180f85f2c: sub rax, rsi
    rax = t96;

    // 0x180f85f2f: imul rax, r10
    rax = v6828;

    // 0x180f85f33: add rcx, rax
    rcx = v6836;

    // 0x180f85f36: sub rdx, rcx
    rdx = t97;

    // 0x180f85f39: mov rcx, qword ptr [rbp - 0x130]
    rcx = v2993;

    // 0x180f85f43: sub rcx, rax
    rcx = t98;

    // 0x180f85f46: add rax, rsi
    rax = t99;

    // 0x180f85f4d: sub rcx, rdx
    rcx = v6866;

    // 0x180f85f50: add rax, rdx
    rax = v6874;

    // 0x180f85f53: imul rcx, rbx
    rcx = t100;

    // 0x180f85f57: add rax, rcx
    rax = t101;

    // 0x180f85f68: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3308;

    // 0x180f85f80: mov rax, qword ptr [rbp - 0x40]
    rax = v4484;

    // 0x180f85f88: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3849;

    // 0x180f85f93: sub rdx, rax
    rdx = v6938;

    // 0x180f85f96: mov rdi, rdx
    rdi = v6960;

    // 0x180f85fa6: imul rdx, qword ptr [rbp - 0x48]
    rdx = v6972;

    // 0x180f85fab: mov rdi, r10
    rdi = v6630;

    // 0x180f85fae: or rdi, r13
    rdi = v6984;

    // 0x180f85fb1: or rdi, rbx
    rdi = t102;

    // 0x180f85fb4: or rdi, qword ptr [rbp - 0x38]
    rdi = v6993;

    // 0x180f85fb8: sub rsi, rax
    rsi = v6954;

    // 0x180f85fbe: imul rsi, rdi
    rsi = t103;

    // 0x180f85fc2: add rax, qword ptr [rbp - 0xe0]
    rax = v3888;

    // 0x180f85fcc: add rax, rsi
    rax = t104;

    // 0x180f85ff2: add rcx, qword ptr [rbp - 0xb8]
    rcx = v2831;

    // 0x180f85ffd: add rcx, qword ptr [rbp - 0x28]
    rcx = v7099;

    // 0x180f86005: add rcx, qword ptr [rbp - 0x90]
    rcx = v7115;

    // 0x180f86013: add rcx, r8
    rcx = t105;

    // 0x180f86020: add rax, rcx
    rax = t106;

    // 0x180f86023: add rax, qword ptr [rbp - 0x80]
    rax = t107;

    // 0x180f86027: mov r12, r14
    r12 = v6248;

    // 0x180f86031: pop rbp
    rbp = v2057;

    // 0x180406c31: mov rsp, r12
    rsp = v7165;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6240;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6482;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6728;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6781;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6906;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6396;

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
    rax = v7043;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7209;

    // 0x18014a178: mov rax, rcx
    rax = v7207;

    // 0x18014a185: mov rsi, rcx
    rsi = v7207;

    // 0x18014a188: imul rsi, r11
    rsi = t108;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7315;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t109;

    // 0x18014a193: mov rcx, rsi
    rcx = v7315;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t110;

    // 0x18014a19a: shr rdx, cl
    rdx = t111;

    // 0x18014a19d: xor rdx, rsi
    rdx = t112;

    // 0x18014a1a0: imul rdx, r11
    rdx = t113;

    // 0x18014a1a4: xor rdx, rax
    rdx = t114;

    // 0x18014a1b1: imul rax, rdx
    rax = t115;

    // 0x18014a1bf: xor rcx, rax
    rcx = t116;

    // 0x18014a1d1: imul rdx, rax
    rdx = t117;

    // 0x18014a1df: xor rsi, rdx
    rsi = t118;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7370;

    // 0x18014a1ea: mov rax, r11
    rax = v7400;

    // 0x18014a1ed: mul r10
    rax = t119;
    rdx = t120;

    // 0x18014a1f0: div r8
    rax = t121;
    rdx = t122;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t123;
    *(uint8_t*)0x7fff001fee4e = t124;
    *(uint8_t*)0x7fff001fee4d = t125;
    *(uint8_t*)0x7fff001fee4c = t126;
    *(uint8_t*)0x7fff001fee4b = t127;
    *(uint8_t*)0x7fff001fee4a = t128;
    *(uint8_t*)0x7fff001fee49 = t129;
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
    *(uint8_t*)0x7fff001fee7f = t130;
    *(uint8_t*)0x7fff001fee7e = t131;
    *(uint8_t*)0x7fff001fee7d = t132;
    *(uint8_t*)0x7fff001fee7c = t133;
    *(uint8_t*)0x7fff001fee7b = t134;
    *(uint8_t*)0x7fff001fee7a = t135;
    *(uint8_t*)0x7fff001fee79 = t136;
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
    *(uint8_t*)0x7fff001fee27 = t137;
    *(uint8_t*)0x7fff001fee26 = t138;
    *(uint8_t*)0x7fff001fee25 = t139;
    *(uint8_t*)0x7fff001fee24 = t140;
    *(uint8_t*)0x7fff001fee23 = t141;
    *(uint8_t*)0x7fff001fee22 = t142;
    *(uint8_t*)0x7fff001fee21 = t143;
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
    *(uint8_t*)0x7fff001feebf = t144;
    *(uint8_t*)0x7fff001feebe = t145;
    *(uint8_t*)0x7fff001feebd = t146;
    *(uint8_t*)0x7fff001feebc = t147;
    *(uint8_t*)0x7fff001feebb = t148;
    *(uint8_t*)0x7fff001feeba = t149;
    *(uint8_t*)0x7fff001feeb9 = t150;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t151;
    *(uint8_t*)0x7fff001feec6 = t152;
    *(uint8_t*)0x7fff001feec5 = t153;
    *(uint8_t*)0x7fff001feec4 = t154;
    *(uint8_t*)0x7fff001feec3 = t155;
    *(uint8_t*)0x7fff001feec2 = t156;
    *(uint8_t*)0x7fff001feec1 = t157;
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
    *(uint8_t*)0x7fff001feee7 = t158;
    *(uint8_t*)0x7fff001feee6 = t159;
    *(uint8_t*)0x7fff001feee5 = t160;
    *(uint8_t*)0x7fff001feee4 = t161;
    *(uint8_t*)0x7fff001feee3 = t162;
    *(uint8_t*)0x7fff001feee2 = t163;
    *(uint8_t*)0x7fff001feee1 = t164;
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
    *(uint8_t*)0x7fff001feeff = t165;
    *(uint8_t*)0x7fff001feefe = t166;
    *(uint8_t*)0x7fff001feefd = t167;
    *(uint8_t*)0x7fff001feefc = t168;
    *(uint8_t*)0x7fff001feefb = t169;
    *(uint8_t*)0x7fff001feefa = t170;
    *(uint8_t*)0x7fff001feef9 = t171;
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
    *(uint8_t*)0x7fff001fef0f = t172;
    *(uint8_t*)0x7fff001fef0e = t173;
    *(uint8_t*)0x7fff001fef0d = t174;
    *(uint8_t*)0x7fff001fef0c = t175;
    *(uint8_t*)0x7fff001fef0b = t176;
    *(uint8_t*)0x7fff001fef0a = t177;
    *(uint8_t*)0x7fff001fef09 = t178;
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
    *(uint8_t*)0x7fff001fef37 = t179;
    *(uint8_t*)0x7fff001fef36 = t180;
    *(uint8_t*)0x7fff001fef35 = t181;
    *(uint8_t*)0x7fff001fef34 = t182;
    *(uint8_t*)0x7fff001fef33 = t183;
    *(uint8_t*)0x7fff001fef32 = t184;
    *(uint8_t*)0x7fff001fef31 = t185;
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
    *(uint8_t*)0x7fff001fef67 = t186;
    *(uint8_t*)0x7fff001fef66 = t187;
    *(uint8_t*)0x7fff001fef65 = t188;
    *(uint8_t*)0x7fff001fef64 = t189;
    *(uint8_t*)0x7fff001fef63 = t190;
    *(uint8_t*)0x7fff001fef62 = t191;
    *(uint8_t*)0x7fff001fef61 = t192;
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
    *(uint8_t*)0x7fff001fef7f = t193;
    *(uint8_t*)0x7fff001fef7e = t194;
    *(uint8_t*)0x7fff001fef7d = t195;
    *(uint8_t*)0x7fff001fef7c = t196;
    *(uint8_t*)0x7fff001fef7b = t197;
    *(uint8_t*)0x7fff001fef7a = t198;
    *(uint8_t*)0x7fff001fef79 = t199;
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
    *(uint8_t*)0x7fff001fefbf = t200;
    *(uint8_t*)0x7fff001fefbe = t201;
    *(uint8_t*)0x7fff001fefbd = t202;
    *(uint8_t*)0x7fff001fefbc = t203;
    *(uint8_t*)0x7fff001fefbb = t204;
    *(uint8_t*)0x7fff001fefba = t205;
    *(uint8_t*)0x7fff001fefb9 = t206;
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

    // 0x18040176e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181453b31: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181453b42: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180f851f1: push rbp
    *(uint8_t*)0x7fff001fee37 = t200;
    *(uint8_t*)0x7fff001fee36 = t201;
    *(uint8_t*)0x7fff001fee35 = t202;
    *(uint8_t*)0x7fff001fee34 = t203;
    *(uint8_t*)0x7fff001fee33 = t204;
    *(uint8_t*)0x7fff001fee32 = t205;
    *(uint8_t*)0x7fff001fee31 = t206;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f85200: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x71;
    *(uint8_t*)0x7fff001fedc6 = 0xa6;
    *(uint8_t*)0x7fff001fedc5 = 0x30;
    *(uint8_t*)0x7fff001fedc4 = 0x1c;
    *(uint8_t*)0x7fff001fedc3 = 0xe4;
    *(uint8_t*)0x7fff001fedc2 = 0x86;
    *(uint8_t*)0x7fff001fedc1 = 0xba;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x180f85209: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t207;
    *(uint8_t*)0x7fff001fecfe = t208;
    *(uint8_t*)0x7fff001fecfd = t209;
    *(uint8_t*)0x7fff001fecfc = t210;
    *(uint8_t*)0x7fff001fecfb = t211;
    *(uint8_t*)0x7fff001fecfa = t212;
    *(uint8_t*)0x7fff001fecf9 = t213;
    *(uint64_t*)0x7fff001fecf8 = v2805;

    // 0x180f85215: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t214;
    *(uint8_t*)0x7fff001fee2e = t215;
    *(uint8_t*)0x7fff001fee2d = t216;
    *(uint8_t*)0x7fff001fee2c = t217;
    *(uint8_t*)0x7fff001fee2b = t218;
    *(uint8_t*)0x7fff001fee2a = t219;
    *(uint8_t*)0x7fff001fee29 = t220;
    *(uint64_t*)0x7fff001fee28 = v2818;

    // 0x180f85223: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t221;
    *(uint8_t*)0x7fff001fed16 = t222;
    *(uint8_t*)0x7fff001fed15 = t223;
    *(uint8_t*)0x7fff001fed14 = t224;
    *(uint8_t*)0x7fff001fed13 = t225;
    *(uint8_t*)0x7fff001fed12 = t226;
    *(uint8_t*)0x7fff001fed11 = t227;
    *(uint64_t*)0x7fff001fed10 = v2833;

    // 0x180f85235: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x180f8524e: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t228;
    *(uint8_t*)0x7fff001fed2e = t229;
    *(uint8_t*)0x7fff001fed2d = t230;
    *(uint8_t*)0x7fff001fed2c = t231;
    *(uint8_t*)0x7fff001fed2b = t232;
    *(uint8_t*)0x7fff001fed2a = t233;
    *(uint8_t*)0x7fff001fed29 = t234;
    *(uint64_t*)0x7fff001fed28 = v2846;

    // 0x180f85261: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x8c946d2624826edf;

    // 0x180f85267: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v2903;

    // 0x180f85277: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x8c946d2624826ee0;

    // 0x180f85284: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t235;
    *(uint8_t*)0x7fff001fed1e = t236;
    *(uint8_t*)0x7fff001fed1d = t237;
    *(uint8_t*)0x7fff001fed1c = t238;
    *(uint8_t*)0x7fff001fed1b = t239;
    *(uint8_t*)0x7fff001fed1a = t240;
    *(uint8_t*)0x7fff001fed19 = t241;
    *(uint64_t*)0x7fff001fed18 = v2935;

    // 0x180f8529d: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t242;
    *(uint8_t*)0x7fff001fedd6 = t243;
    *(uint8_t*)0x7fff001fedd5 = t244;
    *(uint8_t*)0x7fff001fedd4 = t245;
    *(uint8_t*)0x7fff001fedd3 = t246;
    *(uint8_t*)0x7fff001fedd2 = t247;
    *(uint8_t*)0x7fff001fedd1 = t248;
    *(uint64_t*)0x7fff001fedd0 = v2954;

    // 0x180f852a8: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v2967;

    // 0x180f852b3: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t249;
    *(uint8_t*)0x7fff001fed0e = t250;
    *(uint8_t*)0x7fff001fed0d = t251;
    *(uint8_t*)0x7fff001fed0c = t252;
    *(uint8_t*)0x7fff001fed0b = t253;
    *(uint8_t*)0x7fff001fed0a = t254;
    *(uint8_t*)0x7fff001fed09 = t255;
    *(uint64_t*)0x7fff001fed08 = v2980;

    // 0x180f852c1: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x60;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint64_t*)0x7fff001fed00 = v2993;

    // 0x180f852cf: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t256;
    *(uint8_t*)0x7fff001fee06 = t257;
    *(uint8_t*)0x7fff001fee05 = t258;
    *(uint8_t*)0x7fff001fee04 = t259;
    *(uint8_t*)0x7fff001fee03 = t260;
    *(uint8_t*)0x7fff001fee02 = t261;
    *(uint8_t*)0x7fff001fee01 = t262;
    *(uint64_t*)0x7fff001fee00 = v3006;

    // 0x180f852da: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t263;
    *(uint8_t*)0x7fff001fed26 = t264;
    *(uint8_t*)0x7fff001fed25 = t265;
    *(uint8_t*)0x7fff001fed24 = t266;
    *(uint8_t*)0x7fff001fed23 = t267;
    *(uint8_t*)0x7fff001fed22 = t268;
    *(uint8_t*)0x7fff001fed21 = t269;
    *(uint64_t*)0x7fff001fed20 = v3019;

    // 0x180f85311: cmp rdi, r9
    *(bytes<0>*)<sym> = v3051;

    // 0x180f85328: cmp r12, rdi
    *(bytes<0>*)<sym> = 0xb1271cc107c33e03;

    // 0x180f8533b: cmp r12, r9
    *(bytes<0>*)<sym> = 0xb1271cc107c33e04;

    // 0x180f85356: cmp r9, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f853bd: mov qword ptr [r8 + rax], r10
    *(uint64_t*)0x7fff001fedb8 = v3274;

    // 0x180f853db: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0xf5;
    *(uint8_t*)0x7fff001fed36 = 0x18;
    *(uint8_t*)0x7fff001fed35 = 0xb2;
    *(uint8_t*)0x7fff001fed34 = 0x73;
    *(uint8_t*)0x7fff001fed33 = 0x8e;
    *(uint8_t*)0x7fff001fed32 = 0x16;
    *(uint8_t*)0x7fff001fed31 = 0x22;
    *(uint64_t*)0x7fff001fed30 = v3308;

    // 0x180f85409: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t270;
    *(uint8_t*)0x7fff001fed46 = t271;
    *(uint8_t*)0x7fff001fed45 = t272;
    *(uint8_t*)0x7fff001fed44 = t273;
    *(uint8_t*)0x7fff001fed43 = t274;
    *(uint8_t*)0x7fff001fed42 = t275;
    *(uint8_t*)0x7fff001fed41 = t276;
    *(uint64_t*)0x7fff001fed40 = v2952;

    // 0x180f85417: mov qword ptr [rax + r14], r8
    *(uint64_t*)0x7fff001fedb8 = v3358;

    // 0x180f8548f: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x7e;
    *(uint8_t*)0x7fff001fed76 = 0x8d;
    *(uint8_t*)0x7fff001fed75 = 0xb1;
    *(uint8_t*)0x7fff001fed74 = 0x3d;
    *(uint8_t*)0x7fff001fed73 = 0x4b;
    *(uint8_t*)0x7fff001fed72 = 0x58;
    *(uint8_t*)0x7fff001fed71 = 0x1b;
    *(uint64_t*)0x7fff001fed70 = v3508;

    // 0x180f854a6: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0xb7;
    *(uint8_t*)0x7fff001fed66 = 0x5a;
    *(uint8_t*)0x7fff001fed65 = 0xfd;
    *(uint8_t*)0x7fff001fed64 = 0xd2;
    *(uint8_t*)0x7fff001fed63 = 0xc;
    *(uint8_t*)0x7fff001fed62 = 0x73;
    *(uint8_t*)0x7fff001fed61 = 0xa0;
    *(uint64_t*)0x7fff001fed60 = v3547;

    // 0x180f8550f: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0xc0;
    *(uint8_t*)0x7fff001fed4e = 0xba;
    *(uint8_t*)0x7fff001fed4d = 0xf7;
    *(uint8_t*)0x7fff001fed4c = 0xba;
    *(uint8_t*)0x7fff001fed4b = 0xb4;
    *(uint8_t*)0x7fff001fed4a = 0xdc;
    *(uint8_t*)0x7fff001fed49 = 0x85;
    *(uint64_t*)0x7fff001fed48 = v3651;

    // 0x180f8552a: cmp r12, r11
    *(bytes<0>*)<sym> = 0x271cc68392d852b6;

    // 0x180f8553b: mov qword ptr [r11 + rax], r10
    *(uint8_t*)0x7fff001fedbf = 0x78;
    *(uint8_t*)0x7fff001fedbe = 0x15;
    *(uint8_t*)0x7fff001fedbd = 0xf5;
    *(uint8_t*)0x7fff001fedbc = 0x8c;
    *(uint8_t*)0x7fff001fedbb = 0xc1;
    *(uint8_t*)0x7fff001fedba = 0x50;
    *(uint8_t*)0x7fff001fedb9 = 0x25;
    *(uint64_t*)0x7fff001fedb8 = v3670;

    // 0x180f85562: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x7f;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xb6;
    *(uint64_t*)0x7fff001fed78 = v2831;

    // 0x180f855a6: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x72;
    *(uint8_t*)0x7fff001fed6e = 0x5e;
    *(uint8_t*)0x7fff001fed6d = 0xf;
    *(uint8_t*)0x7fff001fed6c = 0xca;
    *(uint8_t*)0x7fff001fed6b = 0x47;
    *(uint8_t*)0x7fff001fed6a = 0x75;
    *(uint8_t*)0x7fff001fed69 = 0xbf;
    *(uint64_t*)0x7fff001fed68 = v3790;

    // 0x180f855ba: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x3e;
    *(uint8_t*)0x7fff001fed5e = 0xa2;
    *(uint8_t*)0x7fff001fed5d = 0xf7;
    *(uint8_t*)0x7fff001fed5c = 0xaa;
    *(uint8_t*)0x7fff001fed5b = 0xdf;
    *(uint8_t*)0x7fff001fed5a = 0xd6;
    *(uint8_t*)0x7fff001fed59 = 0xbb;
    *(uint64_t*)0x7fff001fed58 = v3849;

    // 0x180f855dc: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0xc1;
    *(uint8_t*)0x7fff001fed56 = 0x5d;
    *(uint8_t*)0x7fff001fed55 = 0x8;
    *(uint8_t*)0x7fff001fed54 = 0x55;
    *(uint8_t*)0x7fff001fed53 = 0x20;
    *(uint8_t*)0x7fff001fed52 = 0x29;
    *(uint8_t*)0x7fff001fed51 = 0x44;
    *(uint64_t*)0x7fff001fed50 = v3888;

    // 0x180f855f3: mov qword ptr [rax + r8], r9
    *(uint8_t*)0x180320acf = 0x0;
    *(uint8_t*)0x180320ace = 0x0;
    *(uint8_t*)0x180320acd = 0x0;
    *(uint8_t*)0x180320acc = 0x0;
    *(uint8_t*)0x180320acb = 0x0;
    *(uint8_t*)0x180320aca = 0x0;
    *(uint8_t*)0x180320ac9 = 0x0;
    *(uint64_t*)0x180320ac8 = v3915;

    // 0x180f8562e: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2933;

    // 0x180f85651: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x78;
    *(uint8_t*)0x7fff001fed86 = 0x15;
    *(uint8_t*)0x7fff001fed85 = 0xf5;
    *(uint8_t*)0x7fff001fed84 = 0x8c;
    *(uint8_t*)0x7fff001fed83 = 0xc1;
    *(uint8_t*)0x7fff001fed82 = 0x50;
    *(uint8_t*)0x7fff001fed81 = 0x25;
    *(uint64_t*)0x7fff001fed80 = v4031;

    // 0x180f85740: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v4170;

    // 0x180f85784: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4381;

    // 0x180f857c9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4dc520089c9ad042;

    // 0x180f857d9: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4484;

    // 0x180f8589b: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4712;

    // 0x180f858e7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7039868b64f4100f;

    // 0x180f85918: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4864;

    // 0x180f85926: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x79;
    *(uint8_t*)0x7fff001fed8e = 0x7d;
    *(uint8_t*)0x7fff001fed8d = 0x54;
    *(uint8_t*)0x7fff001fed8c = 0xb;
    *(uint8_t*)0x7fff001fed8b = 0x77;
    *(uint8_t*)0x7fff001fed8a = 0x9e;
    *(uint8_t*)0x7fff001fed89 = 0xaa;
    *(uint64_t*)0x7fff001fed88 = v4893;

    // 0x180f85a07: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5157;

    // 0x180f85a55: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xac23f26b88250bbe;

    // 0x180f85a89: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5311;

    // 0x180f85b95: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0xde;
    *(uint8_t*)0x7fff001fed96 = 0xe7;
    *(uint8_t*)0x7fff001fed95 = 0xac;
    *(uint8_t*)0x7fff001fed94 = 0xce;
    *(uint8_t*)0x7fff001fed93 = 0xb0;
    *(uint8_t*)0x7fff001fed92 = 0x30;
    *(uint8_t*)0x7fff001fed91 = 0x99;
    *(uint64_t*)0x7fff001fed90 = v2861;

    // 0x180f85bda: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5715;

    // 0x180f85be2: and r11d, r15d
    *(bytes<0>*)<sym> = t277;

    // 0x180f85c48: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t278;
    *(uint8_t*)0x7fff001fedb6 = t279;
    *(uint8_t*)0x7fff001fedb5 = t280;
    *(uint8_t*)0x7fff001fedb4 = t281;
    *(uint8_t*)0x7fff001fedb3 = t282;
    *(uint8_t*)0x7fff001fedb2 = t283;
    *(uint8_t*)0x7fff001fedb1 = t284;
    *(uint64_t*)0x7fff001fedb0 = v5866;

    // 0x180f85c52: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5889;

    // 0x180f85c77: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5934;

    // 0x180f85cbd: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x28;
    *(uint8_t*)0x7fff001fee06 = 0xda;
    *(uint8_t*)0x7fff001fee05 = 0x96;
    *(uint8_t*)0x7fff001fee04 = 0xca;
    *(uint8_t*)0x7fff001fee03 = 0x5d;
    *(uint8_t*)0x7fff001fee02 = 0x62;
    *(uint8_t*)0x7fff001fee01 = 0x77;
    *(uint64_t*)0x7fff001fee00 = v6016;

    // 0x180f85cd5: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6049;

    // 0x180f85cf0: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xe6;
    *(uint8_t*)0x7fff001fee16 = 0xfd;
    *(uint8_t*)0x7fff001fee15 = 0x21;
    *(uint8_t*)0x7fff001fee14 = 0xbb;
    *(uint8_t*)0x7fff001fee13 = 0xac;
    *(uint8_t*)0x7fff001fee12 = 0x9f;
    *(uint8_t*)0x7fff001fee11 = 0xee;
    *(uint64_t*)0x7fff001fee10 = v6084;

    // 0x180f85d0c: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6119;

    // 0x180f85d27: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x38;
    *(uint8_t*)0x7fff001fedae = 0xce;
    *(uint8_t*)0x7fff001fedad = 0xc7;
    *(uint8_t*)0x7fff001fedac = 0x60;
    *(uint8_t*)0x7fff001fedab = 0x98;
    *(uint8_t*)0x7fff001fedaa = 0xaa;
    *(uint8_t*)0x7fff001feda9 = 0x5f;
    *(uint64_t*)0x7fff001feda8 = v6152;

    // 0x180f85d63: mov qword ptr [r14], r15
    *(uint8_t*)0x7fff001fee47 = t285;
    *(uint8_t*)0x7fff001fee46 = t286;
    *(uint8_t*)0x7fff001fee45 = t287;
    *(uint8_t*)0x7fff001fee44 = t288;
    *(uint8_t*)0x7fff001fee43 = t289;
    *(uint8_t*)0x7fff001fee42 = t290;
    *(uint8_t*)0x7fff001fee41 = t291;
    *(uint64_t*)0x7fff001fee40 = v5874;

    // 0x180f85d66: mov qword ptr [r14 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t292;
    *(uint8_t*)0x7fff001fee7e = t293;
    *(uint8_t*)0x7fff001fee7d = t294;
    *(uint8_t*)0x7fff001fee7c = t295;
    *(uint8_t*)0x7fff001fee7b = t296;
    *(uint8_t*)0x7fff001fee7a = t297;
    *(uint8_t*)0x7fff001fee79 = t298;
    *(uint64_t*)0x7fff001fee78 = v6240;

    // 0x180f85ddc: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t299;
    *(uint8_t*)0x7fff001fede6 = t300;
    *(uint8_t*)0x7fff001fede5 = t301;
    *(uint8_t*)0x7fff001fede4 = t302;
    *(uint8_t*)0x7fff001fede3 = t303;
    *(uint8_t*)0x7fff001fede2 = t304;
    *(uint8_t*)0x7fff001fede1 = t305;
    *(uint64_t*)0x7fff001fede0 = v6374;

    // 0x180f85e11: mov qword ptr [r14 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t306;
    *(uint8_t*)0x7fff001feebe = t307;
    *(uint8_t*)0x7fff001feebd = t308;
    *(uint8_t*)0x7fff001feebc = t309;
    *(uint8_t*)0x7fff001feebb = t310;
    *(uint8_t*)0x7fff001feeba = t311;
    *(uint8_t*)0x7fff001feeb9 = t312;
    *(uint64_t*)0x7fff001feeb8 = v6482;

    // 0x180f85ed5: mov qword ptr [r14 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t313;
    *(uint8_t*)0x7fff001feec6 = t314;
    *(uint8_t*)0x7fff001feec5 = t315;
    *(uint8_t*)0x7fff001feec4 = t316;
    *(uint8_t*)0x7fff001feec3 = t317;
    *(uint8_t*)0x7fff001feec2 = t318;
    *(uint8_t*)0x7fff001feec1 = t319;
    *(uint64_t*)0x7fff001feec0 = v6728;

    // 0x180f85f02: mov qword ptr [r14 + 0xa0], r12
    *(uint8_t*)0x7fff001feee7 = t320;
    *(uint8_t*)0x7fff001feee6 = t321;
    *(uint8_t*)0x7fff001feee5 = t322;
    *(uint8_t*)0x7fff001feee4 = t323;
    *(uint8_t*)0x7fff001feee3 = t324;
    *(uint8_t*)0x7fff001feee2 = t325;
    *(uint8_t*)0x7fff001feee1 = t326;
    *(uint64_t*)0x7fff001feee0 = v6781;

    // 0x180f85f5a: mov qword ptr [r14 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t327;
    *(uint8_t*)0x7fff001fef0e = t328;
    *(uint8_t*)0x7fff001fef0d = t329;
    *(uint8_t*)0x7fff001fef0c = t330;
    *(uint8_t*)0x7fff001fef0b = t331;
    *(uint8_t*)0x7fff001fef0a = t332;
    *(uint8_t*)0x7fff001fef09 = t333;
    *(uint64_t*)0x7fff001fef08 = v6906;

    // 0x180f85f61: mov qword ptr [r14 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t334;
    *(uint8_t*)0x7fff001fef36 = t335;
    *(uint8_t*)0x7fff001fef35 = t336;
    *(uint8_t*)0x7fff001fef34 = t337;
    *(uint8_t*)0x7fff001fef33 = t338;
    *(uint8_t*)0x7fff001fef32 = t339;
    *(uint8_t*)0x7fff001fef31 = t340;
    *(uint64_t*)0x7fff001fef30 = v6396;

    // 0x180f85fcf: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t341;
    *(uint8_t*)0x7fff001fefb6 = t342;
    *(uint8_t*)0x7fff001fefb5 = t343;
    *(uint8_t*)0x7fff001fefb4 = t344;
    *(uint8_t*)0x7fff001fefb3 = t345;
    *(uint8_t*)0x7fff001fefb2 = t346;
    *(uint8_t*)0x7fff001fefb1 = t347;
    *(uint64_t*)0x7fff001fefb0 = v7043;

    // 0x180f85feb: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x36;
    *(uint8_t*)0x7fff001fefde = 0x19;
    *(uint8_t*)0x7fff001fefdd = 0x7c;
    *(uint8_t*)0x7fff001fefdc = 0xf6;
    *(uint8_t*)0x7fff001fefdb = 0x4b;
    *(uint8_t*)0x7fff001fefda = 0xa1;
    *(uint8_t*)0x7fff001fefd9 = 0xd1;
    *(uint64_t*)0x7fff001fefd8 = v7072;

    // 0x180406c34: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x6c;
    *(uint64_t*)0x7fff001fee38 = 0x180406c39;

    // 0x180406c41: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x6c;
    *(uint64_t*)0x7fff001feff8 = 0x180406c46;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t348;
    *(uint8_t*)0x7fff001feff6 = t349;
    *(uint8_t*)0x7fff001feff5 = t350;
    *(uint8_t*)0x7fff001feff4 = t351;
    *(uint8_t*)0x7fff001feff3 = t352;
    *(uint8_t*)0x7fff001feff2 = t353;
    *(uint8_t*)0x7fff001feff1 = t354;
    *(uint64_t*)0x7fff001feff0 = v7235;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t355;
    *(uint8_t*)0x7fff001fefee = t356;
    *(uint8_t*)0x7fff001fefed = t357;
    *(uint8_t*)0x7fff001fefec = t358;
    *(uint8_t*)0x7fff001fefeb = t359;
    *(uint8_t*)0x7fff001fefea = t360;
    *(uint8_t*)0x7fff001fefe9 = t361;
    *(uint64_t*)0x7fff001fefe8 = v7193;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t362;
    *(uint8_t*)0x7fff001fefe6 = t363;
    *(uint8_t*)0x7fff001fefe5 = t364;
    *(uint8_t*)0x7fff001fefe4 = t365;
    *(uint8_t*)0x7fff001fefe3 = t366;
    *(uint8_t*)0x7fff001fefe2 = t367;
    *(uint8_t*)0x7fff001fefe1 = t368;
    *(uint64_t*)0x7fff001fefe0 = v7227;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7221;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t369;
```
