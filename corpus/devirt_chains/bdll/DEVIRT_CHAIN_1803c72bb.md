# Devirtualized pseudocode — chain bdll_1803c72bb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c72bb` |
| seed | `0xa5004f1f48977c7d` |
| insns_emulated | `4000` |
| expected_insns | `1044` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1801f4bdc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2938 |
| raw mem_writes | 1781 |
| stmts after lifting | 4719 |
| constant-only writes before fold | 2603 |
| constant-only writes after fold  | 2603 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 1383 |
| CSE duplicate RHS avoided | 327 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0xcefe3af30ffdcef1
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef60
   rip = 0x1801f4be0
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v3638), 0x0)
    t2 = (v3672 + v3664)
    t3 = -(v3679)
    t4 = (v3681 + v2782)
    t5 = (v3689 + 0xffffffffffffffa8)
    t6 = (v3766 + v3691)
    t7 = (v3664 - v3668)
    t8 = (v4025 + v3672)
    t9 = (v4041 + v4033)
   t10 = (v4043 + v4051)
   t11 = zext<?>(v4075)
   t12 = zext<?>(v4078)
   t13 = zext<?>(v4086)
   t14 = zext<?>(v4089)
   t15 = (v4097 >> 0x1a)
   t16 = zext<?>(v4119)
   t17 = zext<?>(v4122)
   t18 = zext<?>(v4140)
   t19 = zext<?>(v4143)
   t20 = (v4144 << 0x1a)
   t21 = (v4090 | v4154)
   t22 = zext<?>(v4168)
   t23 = (v4099 >> 0x34)
   t24 = zext<?>(v4202)
   t25 = concat(extract<63:16>(v4203), (extract<15:0>(v4176) + zext<?>(v4196)))
   t26 = zext<?>(v4214)
   t27 = (v4215 << 0x34)
   t28 = (v4161 & v4224)
   t29 = (v4226 | v4217)
   t30 = (v4320 - v4233)
   t31 = (v4336 - v4233)
   t32 = (v4344 - v4330)
   t33 = (v4360 + v4352)
   t34 = (v4362 + v4381)
   t35 = (v4330 + v4233)
   t36 = (v4233 - v4834)
   t37 = (v5709 ^ v5705)
   t38 = (v5711 * v5705)
   t39 = (v5722 >> 0x3c)
   t40 = (v5731 >> 0x20)
   t41 = (v5733 >> (zext<64>(extract<7:0>(v5724)) & 0x3f))
   t42 = (v5740 ^ v5718)
   t43 = (v5757 * v5705)
   t44 = (v5770 ^ v5768)
   t45 = (v5772 * v5768)
   t46 = (v5783 >> 0x3c)
   t47 = (v5792 >> 0x20)
   t48 = (v5794 >> (zext<64>(extract<7:0>(v5785)) & 0x3f))
   t49 = (v5801 ^ v5779)
   t50 = (v5808 * v5768)
   t51 = (v5764 ^ v5815)
   t52 = (v5826 ^ v5819)
   t53 = (v5837 ^ v5835)
   t54 = (v5839 * v5835)
   t55 = (v5850 >> 0x3c)
   t56 = (v5859 >> 0x20)
   t57 = (v5861 >> (zext<64>(extract<7:0>(v5852)) & 0x3f))
   t58 = (v5868 ^ v5846)
   t59 = (v5875 * v5835)
   t60 = (v5882 ^ v5815)
   t61 = (v5895 ^ v5893)
   t62 = (v5897 * v5893)
   t63 = (v5908 >> 0x3c)
   t64 = (v5917 >> 0x20)
   t65 = (v5919 >> (zext<64>(extract<7:0>(v5910)) & 0x3f))
   t66 = (v5933 ^ v5886)
   t67 = (v5935 | v5828)
   t68 = (v5926 ^ v5904)
   t69 = (v5949 * v5893)
   t70 = (v5956 ^ v5815)
   t71 = (v5967 ^ v5960)
   t72 = (v5969 | v5942)
   t73 = concat(0x0, ((v6034 == 1) ? 0x1 : 0x0))
   t74 = (v6057 ^ v6055)
   t75 = (v6059 * v6055)
   t76 = (v6070 >> 0x3c)
   t77 = (v6079 >> 0x20)
   t78 = (v6081 >> (zext<64>(extract<7:0>(v6072)) & 0x3f))
   t79 = (v6088 ^ v6066)
   t80 = (v6095 * v6055)
   t81 = (v6102 ^ v5815)
   t82 = (v6126 - v5494)
   t83 = (v6158 + v6150)
   t84 = -(v6296)
   t85 = (v6354 * v6296)
   t86 = (v6358 - v6350)
   t87 = (v6356 + v6385)
   t88 = -(v6385)
   t89 = zext<?>(v6436)
   t90 = zext<?>(v6441)
   t91 = concat(0x0, ((v6458 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v6468)
   t93 = (v6477 << 0x1a)
   t94 = (v6442 | v6479)
   t95 = concat(0x0, ((v6505 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v6509)
   t97 = zext<?>(v6517)
   t98 = (v6518 << 0x34)
   t99 = (v6486 & v6533)
  t100 = (v6535 - v6542)
  t101 = (v6544 + v6526)
  t102 = (v6593 - v6585)
  t103 = (v6571 + v6595)
  t104 = -(v6615)
  t105 = -(v6585)
  t106 = (v6639 - v6611)
  t107 = (v6611 + v6585)
  t108 = (v7115 - v7137)
  t109 = (v7139 + v7130)
  t110 = (v7161 - v7159)
  t111 = -(v7183)
  t112 = (v7185 - v7137)
  t113 = (v7203 * v7137)
  t114 = (v7205 - v7175)
  t115 = (v7171 + v7159)
  t116 = -(v7297)
  t117 = (v7417 * v7419)
  t118 = (v7419 - v7355)
  t119 = (v7425 + v7433)
  t120 = (v7421 - v7355)
  t121 = (v7535 + v7543)
  t122 = (v7644 - v7642)
  t123 = (v7661 + v7642)
  t124 = (v7770 + v7762)
  t125 = (v8254 * v8252)
  t126 = (v8260 >> 0x20)
  t127 = (v8269 >> 0x3c)
  t128 = (v8262 >> (zext<64>(extract<7:0>(v8271)) & 0x3f))
  t129 = (v8278 ^ v8256)
  t130 = (v8285 * v8252)
  t131 = (v8292 ^ v8072)
  t132 = concat(extract<63:8>(v8092), 0x1)
  t133 = (v8331 * v8296)
  t134 = (v8337 ^ v8333)
  t135 = concat(extract<63:8>(v8092), 0x0)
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
  t220 = extract<63:56>(v3573)
  t221 = extract<55:48>(v3573)
  t222 = extract<47:40>(v3573)
  t223 = extract<39:32>(v3573)
  t224 = extract<31:24>(v3573)
  t225 = extract<23:16>(v3573)
  t226 = extract<15:8>(v3573)
  t227 = extract<63:56>(v3586)
  t228 = extract<55:48>(v3586)
  t229 = extract<47:40>(v3586)
  t230 = extract<39:32>(v3586)
  t231 = extract<31:24>(v3586)
  t232 = extract<23:16>(v3586)
  t233 = extract<15:8>(v3586)
  t234 = extract<63:56>(v3599)
  t235 = extract<55:48>(v3599)
  t236 = extract<47:40>(v3599)
  t237 = extract<39:32>(v3599)
  t238 = extract<31:24>(v3599)
  t239 = extract<23:16>(v3599)
  t240 = extract<15:8>(v3599)
  t241 = extract<63:56>(v3612)
  t242 = extract<55:48>(v3612)
  t243 = extract<47:40>(v3612)
  t244 = extract<39:32>(v3612)
  t245 = extract<31:24>(v3612)
  t246 = extract<23:16>(v3612)
  t247 = extract<15:8>(v3612)
  t248 = extract<63:56>(v3625)
  t249 = extract<55:48>(v3625)
  t250 = extract<47:40>(v3625)
  t251 = extract<39:32>(v3625)
  t252 = extract<31:24>(v3625)
  t253 = extract<23:16>(v3625)
  t254 = extract<15:8>(v3625)
  t255 = extract<63:56>(v3638)
  t256 = extract<55:48>(v3638)
  t257 = extract<47:40>(v3638)
  t258 = extract<39:32>(v3638)
  t259 = extract<31:24>(v3638)
  t260 = extract<23:16>(v3638)
  t261 = extract<15:8>(v3638)
  t262 = extract<63:56>(v3651)
  t263 = extract<55:48>(v3651)
  t264 = extract<47:40>(v3651)
  t265 = extract<39:32>(v3651)
  t266 = extract<31:24>(v3651)
  t267 = extract<23:16>(v3651)
  t268 = extract<15:8>(v3651)
  t269 = extract<31:0>(v4073)
  t270 = (v4075 & 0x3ffffff)
  t271 = extract<31:0>((0x10 + v4073))
  t272 = (v4086 & 0x3ffffff)
  t273 = extract<63:56>(v4101)
  t274 = extract<55:48>(v4101)
  t275 = extract<47:40>(v4101)
  t276 = extract<39:32>(v4101)
  t277 = extract<31:24>(v4101)
  t278 = extract<23:16>(v4101)
  t279 = extract<15:8>(v4101)
  t280 = extract<31:0>(v4101)
  t281 = (v4119 & 0x3ffffff)
  t282 = (v4089 - v4078)
  t283 = (v4140 + zext<?>(v4134))
  t284 = (v4143 & 0x3ffffff)
  t285 = extract<63:56>(v4176)
  t286 = extract<55:48>(v4176)
  t287 = extract<47:40>(v4176)
  t288 = extract<39:32>(v4176)
  t289 = extract<31:24>(v4176)
  t290 = extract<23:16>(v4176)
  t291 = extract<15:8>(v4176)
  t292 = (v4168 - v4122)
  t293 = extract<31:0>(v4176)
  t294 = (extract<15:0>(v4176) + zext<?>(v4196))
  t295 = zext<?>(v4213)
  t296 = extract<63:56>(v6106)
  t297 = extract<55:48>(v6106)
  t298 = extract<47:40>(v6106)
  t299 = extract<39:32>(v6106)
  t300 = extract<31:24>(v6106)
  t301 = extract<23:16>(v6106)
  t302 = extract<15:8>(v6106)
  t303 = extract<31:0>((0x18 + v6434))
  t304 = (v6436 & 0x3ffffff)
  t305 = (v6441 - 0x18)
  t306 = (extract<31:0>(v6466) + extract<31:0>(v6464))
  t307 = (v6468 & 0x3ffffff)
  t308 = (extract<31:0>(v6507) & extract<31:0>(v6464))
  t309 = (v6509 + extract<31:0>(v4176))
  t310 = extract<63:56>(v6426)
  t311 = extract<55:48>(v6426)
  t312 = extract<47:40>(v6426)
  t313 = extract<39:32>(v6426)
  t314 = extract<31:24>(v6426)
  t315 = extract<23:16>(v6426)
  t316 = extract<15:8>(v6426)
  t317 = extract<63:56>(v6720)
  t318 = extract<55:48>(v6720)
  t319 = extract<47:40>(v6720)
  t320 = extract<39:32>(v6720)
  t321 = extract<31:24>(v6720)
  t322 = extract<23:16>(v6720)
  t323 = extract<15:8>(v6720)
  t324 = extract<63:56>(v7325)
  t325 = extract<55:48>(v7325)
  t326 = extract<47:40>(v7325)
  t327 = extract<39:32>(v7325)
  t328 = extract<31:24>(v7325)
  t329 = extract<23:16>(v7325)
  t330 = extract<15:8>(v7325)
  t331 = extract<63:56>(v7665)
  t332 = extract<55:48>(v7665)
  t333 = extract<47:40>(v7665)
  t334 = extract<39:32>(v7665)
  t335 = extract<31:24>(v7665)
  t336 = extract<23:16>(v7665)
  t337 = extract<15:8>(v7665)
  t338 = extract<63:56>(v7698)
  t339 = extract<55:48>(v7698)
  t340 = extract<47:40>(v7698)
  t341 = extract<39:32>(v7698)
  t342 = extract<31:24>(v7698)
  t343 = extract<23:16>(v7698)
  t344 = extract<15:8>(v7698)
  t345 = extract<63:56>(v8088)
  t346 = extract<55:48>(v8088)
  t347 = extract<47:40>(v8088)
  t348 = extract<39:32>(v8088)
  t349 = extract<31:24>(v8088)
  t350 = extract<23:16>(v8088)
  t351 = extract<15:8>(v8088)
  t352 = extract<63:56>(v8092)
  t353 = extract<55:48>(v8092)
  t354 = extract<47:40>(v8092)
  t355 = extract<39:32>(v8092)
  t356 = extract<31:24>(v8092)
  t357 = extract<23:16>(v8092)
  t358 = extract<15:8>(v8092)
  t359 = extract<63:56>(v8112)
  t360 = extract<55:48>(v8112)
  t361 = extract<47:40>(v8112)
  t362 = extract<39:32>(v8112)
  t363 = extract<31:24>(v8112)
  t364 = extract<23:16>(v8112)
  t365 = extract<15:8>(v8112)
  t366 = extract<63:56>(v8108)
  t367 = extract<55:48>(v8108)
  t368 = extract<47:40>(v8108)
  t369 = extract<39:32>(v8108)
  t370 = extract<31:24>(v8108)
  t371 = extract<23:16>(v8108)
  t372 = extract<15:8>(v8108)
  t373 = extract<63:56>(v8066)
  t374 = extract<55:48>(v8066)
  t375 = extract<47:40>(v8066)
  t376 = extract<39:32>(v8066)
  t377 = extract<31:24>(v8066)
  t378 = extract<23:16>(v8066)
  t379 = extract<15:8>(v8066)
  t380 = extract<63:56>(v8122)
  t381 = extract<55:48>(v8122)
  t382 = extract<47:40>(v8122)
  t383 = extract<39:32>(v8122)
  t384 = extract<31:24>(v8122)
  t385 = extract<23:16>(v8122)
  t386 = extract<15:8>(v8122)
  t387 = extract<63:56>(v8100)
  t388 = extract<55:48>(v8100)
  t389 = extract<47:40>(v8100)
  t390 = extract<39:32>(v8100)
  t391 = extract<31:24>(v8100)
  t392 = extract<23:16>(v8100)
  t393 = extract<15:8>(v8100)
  t394 = extract<63:56>(v8250)
  t395 = extract<55:48>(v8250)
  t396 = extract<47:40>(v8250)
  t397 = extract<39:32>(v8250)
  t398 = extract<31:24>(v8250)
  t399 = extract<23:16>(v8250)
  t400 = extract<15:8>(v8250)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1808d56c6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805c4075: mov rbp, rsp
    rbp = v2770;

    // 0x1805c407f: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x1805c4087: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x1805c4093: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1805c40ad: mov r15, rdx
    r15 = v2826;

    // 0x1805c40e1: mov r11, rax
    r11 = v2890;

    // 0x1805c40e4: xor r11, r10
    r11 = v2892;

    // 0x1805c40eb: mov rcx, r11
    rcx = v2903;

    // 0x1805c40f2: mov rdi, r11
    rdi = v2903;

    // 0x1805c411a: mov r11, rax
    r11 = v2890;

    // 0x1805c411d: xor r11, r10
    r11 = v2953;

    // 0x1805c4124: mov rcx, r11
    rcx = v2964;

    // 0x1805c412b: mov rdx, r11
    rdx = v2964;

    // 0x1805c4156: mov r11, rax
    r11 = v2890;

    // 0x1805c4159: xor r11, rdi
    r11 = v3020;

    // 0x1805c4160: mov rcx, r11
    rcx = v3031;

    // 0x1805c4167: mov rbx, r11
    rbx = v3031;

    // 0x1805c418a: or rcx, r10
    rcx = v3013;

    // 0x1805c419b: xor rax, r10
    rax = v3103;

    // 0x1805c41a2: mov rcx, rax
    rcx = v3112;

    // 0x1805c41a9: mov r11, rax
    r11 = v3112;

    // 0x1805c41d9: imul r9, rdx
    r9 = v2934;

    // 0x1805c41e4: mov rcx, r14
    rcx = v2792;

    // 0x1805c4207: mov r9, rax
    r9 = v3176;

    // 0x1805c420a: xor r9, rsi
    r9 = v3229;

    // 0x1805c4211: mov rcx, r9
    rcx = v3240;

    // 0x1805c4218: mov rbx, r9
    rbx = v3240;

    // 0x1805c422c: mov r11, rax
    r11 = v3176;

    // 0x1805c422f: xor r11, r10
    r11 = v3269;

    // 0x1805c4236: mov rcx, r11
    rcx = v3280;

    // 0x1805c423d: mov r14, r11
    r14 = v3280;

    // 0x1805c4273: mov r10, rax
    r10 = v3176;

    // 0x1805c4276: xor r10, rsi
    r10 = v3347;

    // 0x1805c427d: mov rcx, r10
    rcx = v3369;

    // 0x1805c4284: mov r11, r10
    r11 = v3369;

    // 0x1805c42bc: mov r10, rax
    r10 = v3176;

    // 0x1805c42bf: xor r10, r9
    r10 = v3445;

    // 0x1805c42c6: mov rcx, r10
    rcx = v3456;

    // 0x1805c42cd: mov r11, r10
    r11 = v3456;

    // 0x1805c4310: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1805c431c: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1805c4324: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1805c4330: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1805c433c: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1805c434b: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1805c4357: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1805c4366: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1805c4375: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x1805c4381: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x1805c4389: mov cl, byte ptr [rdi + r13]
    rcx = t1;

    // 0x1805c438d: mov rax, r13
    rax = v3191;

    // 0x1805c439d: lea r9, [rdi + rsi]
    r9 = t2;

    // 0x1805c43a1: neg r9
    r9 = t3;

    // 0x1805c43a4: lea r11, [r9 + rbp]
    r11 = t4;

    // 0x1805c43a8: add r11, -0x58
    r11 = t5;

    // 0x1805c43ac: shr cl, 4
    rcx = t1;

    // 0x1805c43c5: mov r12, r10
    r12 = v3708;

    // 0x1805c43c8: xor r12, r15
    r12 = v3715;

    // 0x1805c43cf: mov rcx, r12
    rcx = v3737;

    // 0x1805c43d6: mov r14, r12
    r14 = v3737;

    // 0x1805c43ea: add r9, r11
    r9 = t6;

    // 0x1805c43fe: mov r12, r10
    r12 = v3708;

    // 0x1805c4401: xor r12, r15
    r12 = v3787;

    // 0x1805c4408: mov rcx, r12
    rcx = v3798;

    // 0x1805c440f: mov r11, r12
    r11 = v3798;

    // 0x1805c443a: mov r12, r10
    r12 = v3708;

    // 0x1805c443d: xor r12, r14
    r12 = v3854;

    // 0x1805c4444: mov rcx, r12
    rcx = v3865;

    // 0x1805c444b: mov r13, r12
    r13 = v3865;

    // 0x1805c446f: or rcx, r15
    rcx = v3847;

    // 0x1805c4480: xor r10, r15
    r10 = v3937;

    // 0x1805c4487: mov rcx, r10
    rcx = v3946;

    // 0x1805c448e: mov r12, r10
    r12 = v3946;

    // 0x1805c44bc: mov rdx, rcx
    rdx = v4014;

    // 0x1805c44bf: mov r12, rax
    r12 = v3668;

    // 0x1805c44c2: sub rsi, rax
    rsi = t7;

    // 0x1805c44c5: add rsi, rdi
    rsi = t8;

    // 0x1805c44d2: add rcx, rsi
    rcx = t9;

    // 0x1805c44d5: imul r9, rdx
    r9 = v3768;

    // 0x1805c44d9: mov rax, rdx
    rax = v4021;

    // 0x1805c44dc: add rcx, r9
    rcx = t10;

    // 0x1805c44df: mov r13, qword ptr [rbp - 8]
    r13 = v2826;

    // 0x1805c44ec: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3651;

    // 0x1805c44f0: mov edx, esi
    rdx = t11;

    // 0x1805c44f2: and edx, edi
    rdx = t12;

    // 0x1805c44f4: lea r14d, [rsi + 0x10]
    r14 = t13;

    // 0x1805c44f8: and r14d, edi
    r14 = t14;

    // 0x1805c44fb: mov r10, rsi
    r10 = v4073;

    // 0x1805c44fe: mov r9, rsi
    r9 = v4073;

    // 0x1805c4501: shr r10, 0x1a
    r10 = t15;

    // 0x1805c450c: mov esi, r10d
    rsi = t16;

    // 0x1805c450f: and esi, edi
    rsi = t17;

    // 0x1805c451a: mov edx, r10d
    rdx = t18;

    // 0x1805c451d: adc edx, 0
    rdx = t19;

    // 0x1805c4520: mov edi, edx
    rdi = t19;

    // 0x1805c4522: shl rdx, 0x1a
    rdx = t20;

    // 0x1805c4526: or r14, rdx
    r14 = t21;

    // 0x1805c4529: and edi, r11d
    rdi = t22;

    // 0x1805c452c: shr r9, 0x34
    r9 = t23;

    // 0x1805c4539: mov edx, r9d
    rdx = t24;

    // 0x1805c453c: adc dx, 0
    rdx = t25;

    // 0x1805c4540: movzx edx, dx
    rdx = t26;

    // 0x1805c4543: shl rdx, 0x34
    rdx = t27;

    // 0x1805c4551: and r14, rsi
    r14 = t28;

    // 0x1805c4554: or r14, rdx
    r14 = t29;

    // 0x1805c458f: mov r10, qword ptr [rbp - 0x10]
    r10 = v2852;

    // 0x1805c4593: mov rsi, r10
    rsi = v4298;

    // 0x1805c45a6: mov rsi, r12
    rsi = v4023;

    // 0x1805c45a9: sub rsi, r14
    rsi = t30;

    // 0x1805c45ac: imul rsi, r11
    rsi = v4322;

    // 0x1805c45b0: mov r15, qword ptr [rbp - 0x40]
    r15 = v2792;

    // 0x1805c45b7: sub rdx, r14
    rdx = t31;

    // 0x1805c45ba: sub rdx, rsi
    rdx = t32;

    // 0x1805c45c7: add r9, rdx
    r9 = t33;

    // 0x1805c45ce: imul rdi, rax
    rdi = v4312;

    // 0x1805c45d2: add r9, rdi
    r9 = t34;

    // 0x1805c45e0: add rsi, r14
    rsi = t35;

    // 0x1805c4636: imul rcx, r11
    rcx = v4459;

    // 0x1805c464d: imul rsi, rax
    rsi = v4486;

    // 0x1805c465e: add r9, rdi
    r9 = v4544;

    // 0x1805c466f: mov rdx, r12
    rdx = v4418;

    // 0x1805c4672: xor rdx, rdi
    rdx = v4575;

    // 0x1805c4679: mov rcx, rdx
    rcx = v4586;

    // 0x1805c4680: mov rsi, rdx
    rsi = v4586;

    // 0x1805c4697: mov r9, r12
    r9 = v4418;

    // 0x1805c469a: xor r9, r8
    r9 = v4622;

    // 0x1805c46a1: mov rcx, r9
    rcx = v4633;

    // 0x1805c46a8: mov rdx, r9
    rdx = v4633;

    // 0x1805c46ca: mov r8, r12
    r8 = v4418;

    // 0x1805c46cd: xor r8, rdi
    r8 = v4684;

    // 0x1805c46d4: mov rcx, r8
    rcx = v4695;

    // 0x1805c46db: mov r9, r8
    r9 = v4695;

    // 0x1805c4716: mov r8, r12
    r8 = v4418;

    // 0x1805c4719: xor r8, rdi
    r8 = v4767;

    // 0x1805c4720: mov rcx, r8
    rcx = v4778;

    // 0x1805c4727: mov r9, r8
    r9 = v4778;

    // 0x1805c474c: sub r14, r15
    r14 = t36;

    // 0x1805c4755: mov rdx, r12
    rdx = v4418;

    // 0x1805c475c: mov rsi, r12
    rsi = v4418;

    // 0x1805c47aa: mov rdi, r12
    rdi = v4418;

    // 0x1805c47d3: mov r13, qword ptr [rbp - 0x38]
    r13 = v2807;

    // 0x1805c47f8: mov rax, qword ptr [rbp - 0x18]
    rax = v3176;

    // 0x1805c47fc: xor rax, rdi
    rax = v5076;

    // 0x1805c4803: mov rcx, rax
    rcx = v5087;

    // 0x1805c480a: mov r8, rax
    r8 = v5087;

    // 0x1805c4847: sub r10, rax
    r10 = v5166;

    // 0x1805c4852: mov rdx, rcx
    rdx = v5176;

    // 0x1805c485c: add r10, rax
    r10 = v5162;

    // 0x1805c4869: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2794;

    // 0x1805c486d: mov rsi, rbx
    rsi = v5205;

    // 0x1805c4870: xor rsi, rax
    rsi = v5203;

    // 0x1805c4877: mov rcx, rsi
    rcx = v5216;

    // 0x1805c487e: mov r8, rsi
    r8 = v5216;

    // 0x1805c4895: mov r9, rbx
    r9 = v5205;

    // 0x1805c4898: xor r9, rdi
    r9 = v5252;

    // 0x1805c489f: mov rcx, r9
    rcx = v5263;

    // 0x1805c48a6: mov rsi, r9
    rsi = v5263;

    // 0x1805c48c8: mov rdi, rbx
    rdi = v5205;

    // 0x1805c48cb: xor rdi, rax
    rdi = v5314;

    // 0x1805c48d2: mov rcx, rdi
    rcx = v5325;

    // 0x1805c48d9: mov r9, rdi
    r9 = v5325;

    // 0x1805c490e: mov rsi, rax
    rsi = v5394;

    // 0x1805c492d: sub rax, r14
    rax = v5431;

    // 0x1805c4930: imul rax, r11
    rax = v5439;

    // 0x1805c493e: mov rdx, r13
    rdx = v5046;

    // 0x1805c4952: sub r14, r10
    r14 = v5484;

    // 0x1805c4955: imul r14, rax
    r14 = v5486;

    // 0x1805c4959: mov rax, rcx
    rax = v5356;

    // 0x1805c496c: mov r9, rbx
    r9 = v5205;

    // 0x1805c496f: mov rdi, rbx
    rdi = v5205;

    // 0x1805c4972: xor r9, rsi
    r9 = v5509;

    // 0x1805c4979: mov rcx, r9
    rcx = v5522;

    // 0x1805c4980: mov rbx, r9
    rbx = v5522;

    // 0x1805c49a9: mov rbx, rax
    rbx = v5592;

    // 0x1805c49ba: mov r11, rdi
    r11 = v5513;

    // 0x1805c49bd: xor r11, rsi
    r11 = v5598;

    // 0x1805c49c4: mov rcx, r11
    rcx = v5609;

    // 0x1805c49cb: mov rdi, r11
    rdi = v5609;

    // 0x1805c49d7: mov r13, rbx
    r13 = v5638;

    // 0x1805c49ef: mov rax, rdi
    rax = v5669;

    // 0x1805c49f2: sub rax, r10
    rax = v5687;

    // 0x1805c4a02: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3612;

    // 0x1805c4a06: mov rbx, rdi
    rbx = v5707;

    // 0x1805c4a09: xor rbx, r8
    rbx = t37;

    // 0x1805c4a0c: imul rbx, r8
    rbx = t38;

    // 0x1805c4a10: mov rcx, rbx
    rcx = v5718;

    // 0x1805c4a13: shr rcx, 0x3c
    rcx = t39;

    // 0x1805c4a17: mov r11, rbx
    r11 = v5718;

    // 0x1805c4a1a: shr r11, 0x20
    r11 = t40;

    // 0x1805c4a1e: shr r11, cl
    r11 = t41;

    // 0x1805c4a2e: xor r11, rbx
    r11 = t42;

    // 0x1805c4a31: imul r11, r8
    r11 = t43;

    // 0x1805c4a3f: mov rbx, rdi
    rbx = v5707;

    // 0x1805c4a42: xor rbx, r8
    rbx = t44;

    // 0x1805c4a45: imul rbx, r8
    rbx = t45;

    // 0x1805c4a49: mov rcx, rbx
    rcx = v5779;

    // 0x1805c4a4c: shr rcx, 0x3c
    rcx = t46;

    // 0x1805c4a50: mov rax, rbx
    rax = v5779;

    // 0x1805c4a53: shr rax, 0x20
    rax = t47;

    // 0x1805c4a57: shr rax, cl
    rax = t48;

    // 0x1805c4a5a: xor rax, rbx
    rax = t49;

    // 0x1805c4a5d: imul rax, r8
    rax = t50;

    // 0x1805c4a61: xor r11, rax
    r11 = t51;

    // 0x1805c4a6e: xor r8, r11
    r8 = t52;

    // 0x1805c4a7b: mov r15, rdi
    r15 = v5707;

    // 0x1805c4a7e: xor r15, rbx
    r15 = t53;

    // 0x1805c4a81: imul r15, rbx
    r15 = t54;

    // 0x1805c4a85: mov rcx, r15
    rcx = v5846;

    // 0x1805c4a88: shr rcx, 0x3c
    rcx = t55;

    // 0x1805c4a8c: mov r11, r15
    r11 = v5846;

    // 0x1805c4a8f: shr r11, 0x20
    r11 = t56;

    // 0x1805c4a93: shr r11, cl
    r11 = t57;

    // 0x1805c4a96: xor r11, r15
    r11 = t58;

    // 0x1805c4a99: imul r11, rbx
    r11 = t59;

    // 0x1805c4a9d: xor r11, rax
    r11 = t60;

    // 0x1805c4aaa: mov r15, rdi
    r15 = v5707;

    // 0x1805c4aad: xor r15, rbx
    r15 = t61;

    // 0x1805c4ab0: imul r15, rbx
    r15 = t62;

    // 0x1805c4ab4: mov rcx, r15
    rcx = v5904;

    // 0x1805c4ab7: shr rcx, 0x3c
    rcx = t63;

    // 0x1805c4abb: mov r12, r15
    r12 = v5904;

    // 0x1805c4abe: shr r12, 0x20
    r12 = t64;

    // 0x1805c4ac2: shr r12, cl
    r12 = t65;

    // 0x1805c4acf: xor rcx, r11
    rcx = t66;

    // 0x1805c4ad2: or rcx, r8
    rcx = t67;

    // 0x1805c4ad5: xor r12, r15
    r12 = t68;

    // 0x1805c4ad8: imul r12, rbx
    r12 = t69;

    // 0x1805c4adc: xor r12, rax
    r12 = t70;

    // 0x1805c4ae9: xor r11, r12
    r11 = t71;

    // 0x1805c4af0: mov r12, qword ptr [rbp - 8]
    r12 = v2826;

    // 0x1805c4af9: lea r8, [r14 + rsi]
    r8 = v5494;

    // 0x1805c4afd: lea r15, [r10 + r8]
    r15 = v5991;

    // 0x1805c4b1b: or r11, rcx
    r11 = t72;

    // 0x1805c4b28: mov r11, qword ptr [rbp - 0x20]
    r11 = v4556;

    // 0x1805c4b34: sete dl
    rdx = t73;

    // 0x1805c4b41: mov rbx, rdi
    rbx = v5707;

    // 0x1805c4b44: xor rbx, r11
    rbx = t74;

    // 0x1805c4b47: imul rbx, r11
    rbx = t75;

    // 0x1805c4b4b: mov rcx, rbx
    rcx = v6066;

    // 0x1805c4b4e: shr rcx, 0x3c
    rcx = t76;

    // 0x1805c4b52: mov rdi, rbx
    rdi = v6066;

    // 0x1805c4b55: shr rdi, 0x20
    rdi = t77;

    // 0x1805c4b59: shr rdi, cl
    rdi = t78;

    // 0x1805c4b5c: xor rdi, rbx
    rdi = t79;

    // 0x1805c4b5f: imul rdi, r11
    rdi = t80;

    // 0x1805c4b63: xor rdi, rax
    rdi = t81;

    // 0x1805c4b6d: mov rax, rdi
    rax = v6106;

    // 0x1805c4b70: sub rax, r10
    rax = v6124;

    // 0x1805c4b73: sub rax, r14
    rax = t82;

    // 0x1805c4b76: sub rax, rsi
    rax = v6134;

    // 0x1805c4b79: sub rax, r13
    rax = v6142;

    // 0x1805c4b86: add rcx, rax
    rcx = t83;

    // 0x1805c4b89: mov rax, r12
    rax = v5980;

    // 0x1805c4b8e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4055;

    // 0x1805c4b98: mov r11, rdx
    r11 = v6170;

    // 0x1805c4b9b: add r15, r13
    r15 = v5993;

    // 0x1805c4b9e: add r15, rcx
    r15 = v6192;

    // 0x1805c4bae: add r10, qword ptr [rbp - 0x48]
    r10 = v3560;

    // 0x1805c4bb5: add r10, r13
    r10 = v6226;

    // 0x1805c4bb8: add r10, rcx
    r10 = v6234;

    // 0x1805c4bcc: mov r14, rsi
    r14 = v6179;

    // 0x1805c4bcf: add rcx, rax
    rcx = v6252;

    // 0x1805c4bdd: mov r12, qword ptr [rbp - 0x20]
    r12 = v6040;

    // 0x1805c4be1: mov rax, r12
    rax = v6292;

    // 0x1805c4be4: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3573;

    // 0x1805c4beb: sub rax, rdi
    rax = t84;

    // 0x1805c4bf9: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5414;

    // 0x1805c4c00: lea rsi, [rdx + rcx]
    rsi = v6313;

    // 0x1805c4c07: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4257;

    // 0x1805c4c10: mov r8, qword ptr [rbp - 0x18]
    r8 = v5466;

    // 0x1805c4c17: mov r10, qword ptr [rbp - 0x10]
    r10 = v6005;

    // 0x1805c4c1b: or rdx, r10
    rdx = v6334;

    // 0x1805c4c1e: imul rdx, rax
    rdx = v6298;

    // 0x1805c4c2c: mov rax, rdi
    rax = v6296;

    // 0x1805c4c2f: imul rbx, rdi
    rbx = t85;

    // 0x1805c4c33: sub rbx, rdx
    rbx = t86;

    // 0x1805c4c3e: add rbx, rdx
    rbx = v6350;

    // 0x1805c4c41: add rax, rbx
    rax = t87;

    // 0x1805c4c44: neg rbx
    rbx = t88;

    // 0x1805c4c4b: mov r15, r14
    r15 = v6264;

    // 0x1805c4c52: add rbx, rax
    rbx = v6393;

    // 0x1805c4c55: mov rax, qword ptr [rbp - 0x50]
    rax = v3651;

    // 0x1805c4c59: lea edx, [rax + 0x18]
    rdx = t89;

    // 0x1805c4c61: and edx, eax
    rdx = t90;

    // 0x1805c4c68: setb al
    rax = t91;

    // 0x1805c4c6b: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4101;

    // 0x1805c4c72: add ecx, eax
    rcx = t92;

    // 0x1805c4c74: mov rdi, rcx
    rdi = v6469;

    // 0x1805c4c77: shl rdi, 0x1a
    rdi = t93;

    // 0x1805c4c7b: or rdx, rdi
    rdx = t94;

    // 0x1805c4c86: sete dil
    rdi = t95;

    // 0x1805c4c8a: and edi, eax
    rdi = t96;

    // 0x1805c4c8c: add edi, dword ptr [rbp - 0xd8]
    rdi = t97;

    // 0x1805c4c92: shl rdi, 0x34
    rdi = t98;

    // 0x1805c4ca0: and rdx, rax
    rdx = t99;

    // 0x1805c4ca3: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3586;

    // 0x1805c4caa: sub rdx, rcx
    rdx = t100;

    // 0x1805c4cad: add rdx, rdi
    rdx = t101;

    // 0x1805c4ccb: mov r14, qword ptr [rbp - 0xb0]
    r14 = v5176;

    // 0x1805c4cd6: add rcx, rdx
    rcx = v6542;

    // 0x1805c4cd9: mov rax, qword ptr [rbp - 0x40]
    rax = v2792;

    // 0x1805c4cdd: sub rax, rcx
    rax = t102;

    // 0x1805c4ce0: add rdi, rax
    rdi = t103;

    // 0x1805c4ce3: imul rdi, r8
    rdi = v6603;

    // 0x1805c4ce7: add rdx, rdi
    rdx = v6611;

    // 0x1805c4cea: neg rdx
    rdx = t104;

    // 0x1805c4ced: mov rax, rdx
    rax = v6623;

    // 0x1805c4cf5: mov r9, qword ptr [rbp - 0xd0]
    r9 = v4393;

    // 0x1805c4cfc: sub r9, rcx
    r9 = t105;

    // 0x1805c4cff: sub r9, rdi
    r9 = t106;

    // 0x1805c4d02: sub r9, rax
    r9 = v6647;

    // 0x1805c4d09: mov r8, r15
    r8 = v6413;

    // 0x1805c4d0c: or r8, r11
    r8 = v6190;

    // 0x1805c4d0f: sub rdx, rax
    rdx = v6623;

    // 0x1805c4d12: sub rdx, r9
    rdx = v6676;

    // 0x1805c4d19: add rdi, rcx
    rdi = t107;

    // 0x1805c4d1c: add rdi, rax
    rdi = v6696;

    // 0x1805c4d1f: add rdi, r9
    rdi = v6704;

    // 0x1805c4d22: add rdi, rdx
    rdi = v6712;

    // 0x1805c4d25: mov r9, r12
    r9 = v6292;

    // 0x1805c4d58: mov r10, r9
    r10 = v6728;

    // 0x1805c4d5b: mov r13, r9
    r13 = v6728;

    // 0x1805c4d81: mov rax, qword ptr [rbp - 0xc0]
    rax = v5057;

    // 0x1805c4d88: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5447;

    // 0x1805c4db5: mov rsi, r13
    rsi = v6789;

    // 0x1805c4de8: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x1805c4dec: mov rcx, qword ptr [rbp - 8]
    rcx = v6266;

    // 0x1805c4e39: mov r9, qword ptr [rbp - 0x108]
    r9 = v3599;

    // 0x1805c4e40: sub rdx, r9
    rdx = t108;

    // 0x1805c4e43: add rdx, r10
    rdx = t109;

    // 0x1805c4e4a: lea rsi, [r9 + rdx]
    rsi = v7137;

    // 0x1805c4e4e: mov rax, qword ptr [rbp - 0x90]
    rax = v3638;

    // 0x1805c4e55: sub rax, rsi
    rax = t110;

    // 0x1805c4e58: imul rax, qword ptr [rbp - 0x18]
    rax = v7163;

    // 0x1805c4e5d: add rdx, rax
    rdx = v7171;

    // 0x1805c4e60: mov rdi, rdx
    rdi = v7175;

    // 0x1805c4e63: neg rdi
    rdi = t111;

    // 0x1805c4e66: mov r8, rdi
    r8 = v7185;

    // 0x1805c4e69: sub rdi, r9
    rdi = t112;

    // 0x1805c4e76: imul rcx, r9
    rcx = t113;

    // 0x1805c4e7a: mov r15, qword ptr [rbp - 0x60]
    r15 = v5638;

    // 0x1805c4e82: add rdi, qword ptr [rbp - 0x78]
    rdi = v7195;

    // 0x1805c4e86: sub rdi, r8
    rdi = v7215;

    // 0x1805c4e89: mov r11, qword ptr [rbp - 0x10]
    r11 = v6005;

    // 0x1805c4e91: sub rcx, rdx
    rcx = t114;

    // 0x1805c4e94: sub rcx, r8
    rcx = v7237;

    // 0x1805c4e97: sub rcx, rdi
    rcx = v7245;

    // 0x1805c4e9a: add rdi, r8
    rdi = v7211;

    // 0x1805c4e9d: add rax, rsi
    rax = t115;

    // 0x1805c4ea0: add rdx, rdi
    rdx = v7175;

    // 0x1805c4ea3: add rax, rdi
    rax = v7269;

    // 0x1805c4eab: add rdx, rcx
    rdx = v7277;

    // 0x1805c4eae: add rax, rcx
    rax = v7285;

    // 0x1805c4eb1: neg rdx
    rdx = t116;

    // 0x1805c4eb9: add rax, rdx
    rax = v7305;

    // 0x1805c4ece: mov rax, qword ptr [rbp - 0x38]
    rax = v2807;

    // 0x1805c4ee1: or rsi, qword ptr [rbp - 0x70]
    rsi = v4257;

    // 0x1805c4ef6: mov rax, qword ptr [rbp - 0x88]
    rax = v3517;

    // 0x1805c4f19: add rdi, r9
    rdi = v7403;

    // 0x1805c4f2a: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3625;

    // 0x1805c4f31: imul rax, rcx
    rax = t117;

    // 0x1805c4f35: sub rcx, rbx
    rcx = t118;

    // 0x1805c4f42: add rcx, rdx
    rcx = t119;

    // 0x1805c4f45: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3560;

    // 0x1805c4f49: lea r13, [rdx + r10]
    r13 = v7443;

    // 0x1805c4f5a: mov rdx, r15
    rdx = v7209;

    // 0x1805c4f61: sub r9, rdi
    r9 = v7399;

    // 0x1805c4f6e: add r12, r9
    r12 = v7471;

    // 0x1805c4f71: mov r14, qword ptr [rbp - 0x18]
    r14 = v5466;

    // 0x1805c4f75: imul r12, r14
    r12 = v7473;

    // 0x1805c4f8d: or rdx, r11
    rdx = v7231;

    // 0x1805c4f90: or rsi, rdx
    rsi = v7509;

    // 0x1805c4f97: sub rax, rbx
    rax = t120;

    // 0x1805c4f9a: sub rax, rsi
    rax = v7527;

    // 0x1805c4fa7: add rax, r11
    rax = t121;

    // 0x1805c4faa: sub rcx, rsi
    rcx = v7435;

    // 0x1805c4fad: add rsi, rbx
    rsi = v7355;

    // 0x1805c4fb0: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6190;

    // 0x1805c4fb8: sub rcx, rax
    rcx = v7553;

    // 0x1805c4fbb: add rsi, rax
    rsi = v7561;

    // 0x1805c4fcb: mov r11, qword ptr [rbp - 0x30]
    r11 = v6264;

    // 0x1805c4fd3: add rax, rcx
    rax = v7593;

    // 0x1805c4fd6: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2673;

    // 0x1805c4fe1: or r14, rbx
    r14 = v7481;

    // 0x1805c4fe4: or r14, rdx
    r14 = v7628;

    // 0x1805c4fe7: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3651;

    // 0x1805c4feb: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3638;

    // 0x1805c4ff2: sub rdx, rcx
    rdx = t122;

    // 0x1805c4ff5: or r14, r11
    r14 = v7635;

    // 0x1805c4ff8: imul rdx, r14
    rdx = v7646;

    // 0x1805c4ffc: add rdx, rcx
    rdx = t123;

    // 0x1805c5006: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6040;

    // 0x1805c500a: sub rcx, rdx
    rcx = v7642;

    // 0x1805c500d: imul rcx, r14
    rcx = v7686;

    // 0x1805c5011: add rcx, rdx
    rcx = v7694;

    // 0x1805c501b: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2794;

    // 0x1805c501f: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4418;

    // 0x1805c5023: sub rcx, rdx
    rcx = v7717;

    // 0x1805c502a: add rcx, rdx
    rcx = v7719;

    // 0x1805c5034: add r10, r8
    r10 = v7459;

    // 0x1805c5037: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6106;

    // 0x1805c503e: sub rcx, r10
    rcx = v7760;

    // 0x1805c504b: add rax, rcx
    rax = t124;

    // 0x1805c5052: add r10, rax
    r10 = v7780;

    // 0x1805c505f: sub rcx, r10
    rcx = v7792;

    // 0x1805c5062: add r8, r13
    r8 = v7445;

    // 0x1805c5065: add r8, rax
    r8 = v7802;

    // 0x1805c5079: add rax, rcx
    rax = v7820;

    // 0x1805c50c1: sub r9, r15
    r9 = v7487;

    // 0x1805c50d6: sub r9, rax
    r9 = v7906;

    // 0x1805c50ea: sub r9, rcx
    r9 = v7928;

    // 0x1805c50fe: add rdi, qword ptr [rbp - 0x118]
    rdi = v3541;

    // 0x1805c5108: add rdi, r15
    rdi = v7980;

    // 0x1805c510b: add rdi, rax
    rdi = v7988;

    // 0x1805c510e: add rdi, rcx
    rdi = v7996;

    // 0x1805c5111: add rdi, rdx
    rdi = v8004;

    // 0x1805c5125: mov r12, rsi
    r12 = v7615;

    // 0x1805c512f: pop rbp
    rbp = v2057;

    // 0x180393dbe: mov rsp, r12
    rsp = v8038;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6426;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6720;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7325;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7607;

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
    rsi = v7665;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7698;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7733;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1801f4b4c: sub rsp, 0x58
    rsp = 0x7fff001fef60;

    // 0x1801f4b50: mov r15, rdx
    r15 = v8082;

    // 0x1801f4b53: mov r10, rcx
    r10 = v8080;

    // 0x1801f4b60: mov rdx, r8
    rdx = v8072;

    // 0x1801f4b63: imul rdx, rax
    rdx = t125;

    // 0x1801f4b67: mov rbp, rdx
    rbp = v8256;

    // 0x1801f4b6a: shr rbp, 0x20
    rbp = t126;

    // 0x1801f4b6e: mov rcx, rdx
    rcx = v8256;

    // 0x1801f4b71: shr rcx, 0x3c
    rcx = t127;

    // 0x1801f4b75: shr rbp, cl
    rbp = t128;

    // 0x1801f4b78: xor rbp, rdx
    rbp = t129;

    // 0x1801f4b7b: imul rbp, rax
    rbp = t130;

    // 0x1801f4b7f: xor rbp, r8
    rbp = t131;

    // 0x1801f4b87: mov r11, qword ptr [r10]
    r11 = 0x0;

    // 0x1801f4b8e: mov r14b, 1
    r14 = t132;

    // 0x1801f4b9f: mov rax, qword ptr [r15]
    rax = 0x0;

    // 0x1801f4bac: imul r10, rbp
    r10 = t133;

    // 0x1801f4bba: xor rdx, r10
    rdx = t134;

    // 0x1801f4bbd: mov rdi, r11
    rdi = v8314;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v8316;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v8316;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v8360;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v8366;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v8366;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v8389;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v8395;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v8395;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v8418;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v8424;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v8424;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v8447;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v8453;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v8453;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v8476;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v8482;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v8482;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v8505;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v8511;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v8511;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v8534;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v8540;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v8540;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v8563;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v8569;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v8569;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v8592;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v8598;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v8598;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v8621;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v8627;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v8627;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v8650;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v8656;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v8656;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v8679;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v8685;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v8685;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v8708;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v8714;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v8714;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v8737;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v8743;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v8743;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v8766;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v8772;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v8772;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v8795;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v8801;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v8801;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v8824;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v8830;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v8830;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v8853;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v8859;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v8859;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v8882;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v8888;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v8888;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v8911;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v8917;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v8917;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v8940;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v8946;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v8946;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v8969;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v8975;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v8975;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v8998;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9004;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9004;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v9027;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9033;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9033;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v9056;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9062;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9062;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v9085;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9091;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9091;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v9114;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9120;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9120;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v9143;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9149;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9149;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v9172;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9178;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9178;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v9201;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9207;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9207;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v9230;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9236;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9236;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v9259;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9265;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9265;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v9288;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9294;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9294;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v9317;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9323;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9323;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v9346;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9352;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9352;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v9375;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9381;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9381;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v9404;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9410;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9410;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v9433;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9439;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9439;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v9462;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9468;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9468;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v9491;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9497;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9497;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v9520;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9526;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9526;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v9549;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9555;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9555;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v9578;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9584;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9584;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v9607;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9613;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9613;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v9636;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9642;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9642;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v9665;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9671;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9671;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v9694;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9700;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9700;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v9723;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9729;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9729;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v9752;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9758;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9758;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v9781;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9787;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9787;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v9810;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9816;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9816;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v9839;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9845;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9845;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v9868;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9874;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9874;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v9897;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9903;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9903;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v9926;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9932;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9932;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v9955;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9961;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9961;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v9984;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v9990;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v9990;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10013;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v10019;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v10019;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10042;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v10048;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v10048;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10071;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v10077;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v10077;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10100;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v10106;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v10106;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10129;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v10135;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v10135;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10158;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v10164;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v10164;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10187;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v10193;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v10193;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10216;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v10222;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v10222;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10245;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v10251;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v10251;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10274;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v10280;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v10280;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10303;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v10309;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v10309;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10332;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v10338;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v10338;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10361;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v10367;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v10367;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10390;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v10396;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v10396;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10419;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v10425;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v10425;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10448;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v10454;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v10454;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10477;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v10483;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v10483;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10506;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v10512;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v10512;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10535;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v10541;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v10541;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10564;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v10570;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v10570;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10593;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v10599;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v10599;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10622;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v10628;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v10628;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10651;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v10657;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v10657;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10680;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v10686;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v10686;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10709;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v10715;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v10715;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10738;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v10744;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v10744;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10767;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v10773;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v10773;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10796;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v10802;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v10802;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10825;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v10831;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v10831;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10854;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v10860;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v10860;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10883;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v10889;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v10889;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10912;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v10918;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v10918;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10941;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v10947;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v10947;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10970;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v10976;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v10976;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v10999;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11005;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11005;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v11028;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11034;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11034;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v11057;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11063;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11063;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v11086;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11092;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11092;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v11115;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11121;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11121;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v11144;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11150;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11150;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v11173;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11179;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11179;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v11202;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11208;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11208;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v11231;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11237;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11237;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v11260;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11266;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11266;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v11289;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11295;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11295;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v11318;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11324;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11324;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v11347;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11353;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11353;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v11376;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11382;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11382;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v11405;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11411;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11411;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v11434;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11440;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11440;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v11463;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11469;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11469;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v11492;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11498;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11498;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v11521;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11527;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11527;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v11550;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11556;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11556;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v11579;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11585;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11585;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v11608;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11614;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11614;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v11637;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11643;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11643;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v11666;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11672;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11672;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v11695;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11701;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11701;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v11724;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11730;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11730;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v11753;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11759;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11759;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v11782;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11788;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11788;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v11811;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11817;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11817;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v11840;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11846;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11846;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v11869;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11875;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11875;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v11898;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11904;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11904;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v11927;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11933;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11933;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v11956;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11962;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11962;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v11985;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v11991;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v11991;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v12014;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v12020;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v12020;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v12043;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v12049;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v12049;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v12072;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v12078;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v12078;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v12101;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v12107;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v12107;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v12130;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v12136;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v12136;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v12159;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v12165;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v12165;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v12188;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v12194;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v12194;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v12217;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v12223;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v12223;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v12246;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v12252;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v12252;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v12275;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v12281;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v12281;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v12304;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v12310;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v12310;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v12333;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v12339;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v12339;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v12362;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v12368;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v12368;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v12391;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v12397;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v12397;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v12420;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v12426;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v12426;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v12449;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v12455;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v12455;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v12478;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v12484;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v12484;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v12507;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v12513;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v12513;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v12536;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v12542;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v12542;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v12565;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v12571;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v12571;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v12594;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v12600;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v12600;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v12623;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v12629;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v12629;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v12652;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v12658;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v12658;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v12681;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v12687;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v12687;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v12710;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v12716;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v12716;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v12739;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v12745;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v12745;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v12768;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v12774;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v12774;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v12797;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v12803;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v12803;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v12826;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v12832;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v12832;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v12855;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v12861;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v12861;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v12884;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v12890;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v12890;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v12913;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v12919;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v12919;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v12942;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v12948;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v12948;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v12971;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v12977;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v12977;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13000;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13006;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13006;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13029;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13035;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13035;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13058;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13064;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13064;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13087;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13093;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13093;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13116;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13122;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13122;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13145;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13151;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13151;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13174;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13180;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13180;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13203;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13209;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13209;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13232;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13238;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13238;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13261;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13267;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13267;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13290;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13296;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13296;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13319;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13325;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13325;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13348;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13354;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13354;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13377;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13383;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13383;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13406;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13412;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13412;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13435;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13441;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13441;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13464;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13470;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13470;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13493;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13499;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13499;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13522;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13528;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13528;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13551;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13557;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13557;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13580;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13586;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13586;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13609;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13615;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13615;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13638;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13644;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13644;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13667;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13673;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13673;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13696;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13702;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13702;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13725;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13731;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13731;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13754;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13760;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13760;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13783;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13789;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13789;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13812;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13818;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13818;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13841;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13847;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13847;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13870;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13876;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13876;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13899;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13905;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13905;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13928;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13934;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13934;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13957;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13963;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13963;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v13986;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v13992;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v13992;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v14015;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v14021;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v14021;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v14044;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v14050;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v14050;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v14073;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v14079;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v14079;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v14102;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v14108;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v14108;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v14131;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v14137;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v14137;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v14160;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v14166;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v14166;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v14189;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v14195;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v14195;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v14218;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v14224;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v14224;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v14247;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v14253;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v14253;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v14276;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v14282;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v14282;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v14305;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v14311;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v14311;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v14334;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v14340;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v14340;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v14363;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v14369;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v14369;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v14392;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v14398;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v14398;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v14421;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v14427;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v14427;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v14450;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v14456;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v14456;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v14479;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v14485;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v14485;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v14508;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v14514;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v14514;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v14537;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v14543;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v14543;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v14566;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v14572;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v14572;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v14595;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v14601;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v14601;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v14624;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v14630;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v14630;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v14653;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v14659;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v14659;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v14682;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v14688;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v14688;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v14711;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v14717;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v14717;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v14740;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v14746;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v14746;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v14769;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v14775;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v14775;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v14798;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v14804;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v14804;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v14827;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v14833;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v14833;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v14856;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v14862;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v14862;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v14885;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v14891;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v14891;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v14914;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v14920;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v14920;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v14943;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v14949;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v14949;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v14972;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v14978;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v14978;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15001;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15007;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15007;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15030;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15036;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15036;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15059;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15065;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15065;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15088;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15094;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15094;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15117;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15123;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15123;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15146;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15152;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15152;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15175;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15181;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15181;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15204;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15210;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15210;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15233;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15239;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15239;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15262;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15268;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15268;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15291;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15297;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15297;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15320;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15326;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15326;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15349;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15355;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15355;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15378;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15384;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15384;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15407;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15413;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15413;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15436;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15442;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15442;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15465;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15471;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15471;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15494;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15500;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15500;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15523;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15529;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15529;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15552;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15558;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15558;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15581;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15587;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15587;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15610;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15616;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15616;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15639;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15645;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15645;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15668;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15674;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15674;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15697;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15703;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15703;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15726;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15732;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15732;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15755;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15761;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15761;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15784;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15790;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15790;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15813;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15819;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15819;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15842;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15848;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15848;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15871;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15877;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15877;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15900;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15906;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15906;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15929;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15935;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15935;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15958;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15964;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15964;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v15987;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v15993;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v15993;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v16016;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v16022;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v16022;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v16045;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v16051;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v16051;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v16074;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v16080;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v16080;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v16103;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v16109;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v16109;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v16132;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v16138;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v16138;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v16161;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v16167;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v16167;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v16190;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v16196;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v16196;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v16219;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v16225;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v16225;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v16248;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v16254;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v16254;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v16277;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v16283;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v16283;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v16306;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v16312;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v16312;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v16335;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v16341;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v16341;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v16364;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v16370;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v16370;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v16393;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v16399;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v16399;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v16422;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v16428;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v16428;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v16451;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v16457;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v16457;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v16480;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v16486;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v16486;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v16509;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v16515;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v16515;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v16538;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v16544;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v16544;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v16567;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v16573;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v16573;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v16596;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v16602;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v16602;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v16625;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v16631;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v16631;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v16654;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v16660;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v16660;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v16683;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v16689;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v16689;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v16712;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v16718;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v16718;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v16741;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v16747;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v16747;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v16770;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v16776;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v16776;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v16799;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v16805;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v16805;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v16828;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v16834;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v16834;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v16857;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v16863;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v16863;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v16886;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v16892;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v16892;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v16915;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v16921;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v16921;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v16944;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v16950;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v16950;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v16973;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v16979;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v16979;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v17002;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v17008;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v17008;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v17031;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v17037;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v17037;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v17060;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v17066;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v17066;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v17089;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v17095;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v17095;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v17118;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v17124;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v17124;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v17147;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v17153;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v17153;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v17176;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v17182;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v17182;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v17205;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v17211;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v17211;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v17234;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v17240;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v17240;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v17263;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v17269;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v17269;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v17292;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v17298;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v17298;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v17321;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v17327;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v17327;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v17350;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v17356;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v17356;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v17379;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v17385;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v17385;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v17408;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v17414;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v17414;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v17437;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v17443;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v17443;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v17466;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v17472;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v17472;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v17495;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v17501;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v17501;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v17524;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bc0: mov rsi, rcx
    rsi = v17530;

    // 0x1801f4bc7: cmovae rdi, rcx
    rdi = v17530;

    // 0x1801f4bd0: cmovb rcx, rdx
    rcx = v17553;

    // 0x1801f4bd4: setb r14b
    r14 = t135;

    // 0x1801f4bd8: mov rcx, qword ptr [rsi + rcx]
    rcx = 0x0;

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
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c72d2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1808d56d7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1808d56e8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805c4074: push rbp
    *(uint8_t*)0x7fff001fee37 = t213;
    *(uint8_t*)0x7fff001fee36 = t214;
    *(uint8_t*)0x7fff001fee35 = t215;
    *(uint8_t*)0x7fff001fee34 = t216;
    *(uint8_t*)0x7fff001fee33 = t217;
    *(uint8_t*)0x7fff001fee32 = t218;
    *(uint8_t*)0x7fff001fee31 = t219;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805c408f: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x1805c40a7: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd309bf9e1e62ae50;

    // 0x1805c40b0: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2826;

    // 0x1805c40c8: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2852;

    // 0x1805c40cc: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x1805c41c9: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805c426f: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3176;

    // 0x1805c42eb: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7ac3f519800f76f6;

    // 0x1805c42fb: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3517;

    // 0x1805c4315: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x7f;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xb6;
    *(uint64_t*)0x7fff001fed18 = v3541;

    // 0x1805c4320: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x3e;
    *(uint8_t*)0x7fff001fedee = 0xd3;
    *(uint8_t*)0x7fff001feded = 0x57;
    *(uint8_t*)0x7fff001fedec = 0x7d;
    *(uint8_t*)0x7fff001fedeb = 0x88;
    *(uint8_t*)0x7fff001fedea = 0x25;
    *(uint8_t*)0x7fff001fede9 = 0x3b;
    *(uint64_t*)0x7fff001fede8 = v3560;

    // 0x1805c4329: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t220;
    *(uint8_t*)0x7fff001fed3e = t221;
    *(uint8_t*)0x7fff001fed3d = t222;
    *(uint8_t*)0x7fff001fed3c = t223;
    *(uint8_t*)0x7fff001fed3b = t224;
    *(uint8_t*)0x7fff001fed3a = t225;
    *(uint8_t*)0x7fff001fed39 = t226;
    *(uint64_t*)0x7fff001fed38 = v3573;

    // 0x1805c4335: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t227;
    *(uint8_t*)0x7fff001fed36 = t228;
    *(uint8_t*)0x7fff001fed35 = t229;
    *(uint8_t*)0x7fff001fed34 = t230;
    *(uint8_t*)0x7fff001fed33 = t231;
    *(uint8_t*)0x7fff001fed32 = t232;
    *(uint8_t*)0x7fff001fed31 = t233;
    *(uint64_t*)0x7fff001fed30 = v3586;

    // 0x1805c4344: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t234;
    *(uint8_t*)0x7fff001fed2e = t235;
    *(uint8_t*)0x7fff001fed2d = t236;
    *(uint8_t*)0x7fff001fed2c = t237;
    *(uint8_t*)0x7fff001fed2b = t238;
    *(uint8_t*)0x7fff001fed2a = t239;
    *(uint8_t*)0x7fff001fed29 = t240;
    *(uint64_t*)0x7fff001fed28 = v3599;

    // 0x1805c4353: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t241;
    *(uint8_t*)0x7fff001fee0e = t242;
    *(uint8_t*)0x7fff001fee0d = t243;
    *(uint8_t*)0x7fff001fee0c = t244;
    *(uint8_t*)0x7fff001fee0b = t245;
    *(uint8_t*)0x7fff001fee0a = t246;
    *(uint8_t*)0x7fff001fee09 = t247;
    *(uint64_t*)0x7fff001fee08 = v3612;

    // 0x1805c435f: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t248;
    *(uint8_t*)0x7fff001fed26 = t249;
    *(uint8_t*)0x7fff001fed25 = t250;
    *(uint8_t*)0x7fff001fed24 = t251;
    *(uint8_t*)0x7fff001fed23 = t252;
    *(uint8_t*)0x7fff001fed22 = t253;
    *(uint8_t*)0x7fff001fed21 = t254;
    *(uint64_t*)0x7fff001fed20 = v3625;

    // 0x1805c436e: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t255;
    *(uint8_t*)0x7fff001feda6 = t256;
    *(uint8_t*)0x7fff001feda5 = t257;
    *(uint8_t*)0x7fff001feda4 = t258;
    *(uint8_t*)0x7fff001feda3 = t259;
    *(uint8_t*)0x7fff001feda2 = t260;
    *(uint8_t*)0x7fff001feda1 = t261;
    *(uint64_t*)0x7fff001feda0 = v3638;

    // 0x1805c437d: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t262;
    *(uint8_t*)0x7fff001fede6 = t263;
    *(uint8_t*)0x7fff001fede5 = t264;
    *(uint8_t*)0x7fff001fede4 = t265;
    *(uint8_t*)0x7fff001fede3 = t266;
    *(uint8_t*)0x7fff001fede2 = t267;
    *(uint8_t*)0x7fff001fede1 = t268;
    *(uint64_t*)0x7fff001fede0 = v3651;

    // 0x1805c43c1: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x1805c44ac: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805c44f0: mov edx, esi
    *(bytes<0>*)<sym> = t269;

    // 0x1805c44f2: and edx, edi
    *(bytes<0>*)<sym> = t270;

    // 0x1805c44f4: lea r14d, [rsi + 0x10]
    *(bytes<0>*)<sym> = t271;

    // 0x1805c44f8: and r14d, edi
    *(bytes<0>*)<sym> = t272;

    // 0x1805c4505: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t273;
    *(uint8_t*)0x7fff001fed56 = t274;
    *(uint8_t*)0x7fff001fed55 = t275;
    *(uint8_t*)0x7fff001fed54 = t276;
    *(uint8_t*)0x7fff001fed53 = t277;
    *(uint8_t*)0x7fff001fed52 = t278;
    *(uint8_t*)0x7fff001fed51 = t279;
    *(uint64_t*)0x7fff001fed50 = v4101;

    // 0x1805c450c: mov esi, r10d
    *(bytes<0>*)<sym> = t280;

    // 0x1805c450f: and esi, edi
    *(bytes<0>*)<sym> = t281;

    // 0x1805c4517: cmp r14d, edx
    *(bytes<0>*)<sym> = t282;

    // 0x1805c451a: mov edx, r10d
    *(bytes<0>*)<sym> = t280;

    // 0x1805c451d: adc edx, 0
    *(bytes<0>*)<sym> = t283;

    // 0x1805c4529: and edi, r11d
    *(bytes<0>*)<sym> = t284;

    // 0x1805c4530: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t285;
    *(uint8_t*)0x7fff001fed5e = t286;
    *(uint8_t*)0x7fff001fed5d = t287;
    *(uint8_t*)0x7fff001fed5c = t288;
    *(uint8_t*)0x7fff001fed5b = t289;
    *(uint8_t*)0x7fff001fed5a = t290;
    *(uint8_t*)0x7fff001fed59 = t291;
    *(uint64_t*)0x7fff001fed58 = v4176;

    // 0x1805c4537: cmp edi, esi
    *(bytes<0>*)<sym> = t292;

    // 0x1805c4539: mov edx, r9d
    *(bytes<0>*)<sym> = t293;

    // 0x1805c4540: movzx edx, dx
    *(bytes<0>*)<sym> = t294;
    *(bytes<0>*)<sym> = t295;

    // 0x1805c4563: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x12a9d0434bdc3d69;

    // 0x1805c456a: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4257;

    // 0x1805c457b: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x12a9d0434bdc3d6a;

    // 0x1805c45ca: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4055;

    // 0x1805c45d9: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4393;

    // 0x1805c4605: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x3d;
    *(uint8_t*)0x7fff001fedfe = 0x98;
    *(uint8_t*)0x7fff001fedfd = 0x72;
    *(uint8_t*)0x7fff001fedfc = 0xfe;
    *(uint8_t*)0x7fff001fedfb = 0x3c;
    *(uint8_t*)0x7fff001fedfa = 0x9b;
    *(uint8_t*)0x7fff001fedf9 = 0x10;
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x1805c4661: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v4556;

    // 0x1805c476c: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4418;

    // 0x1805c477b: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805c478a: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805c47e7: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xf3;
    *(uint8_t*)0x7fff001fed76 = 0x93;
    *(uint8_t*)0x7fff001fed75 = 0xcf;
    *(uint8_t*)0x7fff001fed74 = 0x2d;
    *(uint8_t*)0x7fff001fed73 = 0x4c;
    *(uint8_t*)0x7fff001fed72 = 0xe0;
    *(uint8_t*)0x7fff001fed71 = 0xc8;
    *(uint64_t*)0x7fff001fed70 = v5057;

    // 0x1805c481e: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0xf1;
    *(uint8_t*)0x7fff001fed46 = 0xdd;
    *(uint8_t*)0x7fff001fed45 = 0x28;
    *(uint8_t*)0x7fff001fed44 = 0x37;
    *(uint8_t*)0x7fff001fed43 = 0xb;
    *(uint8_t*)0x7fff001fed42 = 0xdf;
    *(uint8_t*)0x7fff001fed41 = 0xcf;
    *(uint64_t*)0x7fff001fed40 = v5127;

    // 0x1805c4855: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5176;

    // 0x1805c48f0: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xdb;
    *(uint8_t*)0x7fff001fed96 = 0xbe;
    *(uint8_t*)0x7fff001fed95 = 0x4;
    *(uint8_t*)0x7fff001fed94 = 0x2;
    *(uint8_t*)0x7fff001fed93 = 0x5b;
    *(uint8_t*)0x7fff001fed92 = 0x9f;
    *(uint8_t*)0x7fff001fed91 = 0xc6;
    *(uint64_t*)0x7fff001fed90 = v5356;

    // 0x1805c4911: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x43;
    *(uint8_t*)0x7fff001fed9e = 0xca;
    *(uint8_t*)0x7fff001fed9d = 0xda;
    *(uint8_t*)0x7fff001fed9c = 0x45;
    *(uint8_t*)0x7fff001fed9b = 0x58;
    *(uint8_t*)0x7fff001fed9a = 0x7b;
    *(uint8_t*)0x7fff001fed99 = 0x12;
    *(uint64_t*)0x7fff001fed98 = v5394;

    // 0x1805c491c: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5414;

    // 0x1805c4934: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xff;
    *(uint8_t*)0x7fff001fed7e = 0xff;
    *(uint8_t*)0x7fff001fed7d = 0xff;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0xff;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xff;
    *(uint64_t*)0x7fff001fed78 = v5447;

    // 0x1805c4944: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5466;

    // 0x1805c49da: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5638;

    // 0x1805c49e8: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0xeb;
    *(uint8_t*)0x7fff001fed4e = 0xd8;
    *(uint8_t*)0x7fff001fed4d = 0x20;
    *(uint8_t*)0x7fff001fed4c = 0x7b;
    *(uint8_t*)0x7fff001fed4b = 0x3e;
    *(uint8_t*)0x7fff001fed4a = 0xd9;
    *(uint8_t*)0x7fff001fed49 = 0x36;
    *(uint64_t*)0x7fff001fed48 = v5669;

    // 0x1805c4b11: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6005;

    // 0x1805c4b30: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6040;

    // 0x1805c4b66: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t296;
    *(uint8_t*)0x7fff001fed6e = t297;
    *(uint8_t*)0x7fff001fed6d = t298;
    *(uint8_t*)0x7fff001fed6c = t299;
    *(uint8_t*)0x7fff001fed6b = t300;
    *(uint8_t*)0x7fff001fed6a = t301;
    *(uint8_t*)0x7fff001fed69 = t302;
    *(uint64_t*)0x7fff001fed68 = v6106;

    // 0x1805c4bd2: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0xf0;
    *(uint8_t*)0x7fff001fee2e = 0x84;
    *(uint8_t*)0x7fff001fee2d = 0x6a;
    *(uint8_t*)0x7fff001fee2c = 0xf4;
    *(uint8_t*)0x7fff001fee2b = 0xb9;
    *(uint8_t*)0x7fff001fee2a = 0x8a;
    *(uint8_t*)0x7fff001fee29 = 0xc7;
    *(uint64_t*)0x7fff001fee28 = v6266;

    // 0x1805c4c36: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6190;

    // 0x1805c4c4e: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6264;

    // 0x1805c4c59: lea edx, [rax + 0x18]
    *(bytes<0>*)<sym> = t303;

    // 0x1805c4c61: and edx, eax
    *(bytes<0>*)<sym> = t304;

    // 0x1805c4c65: cmp edx, 0x18
    *(bytes<0>*)<sym> = t305;

    // 0x1805c4c72: add ecx, eax
    *(bytes<0>*)<sym> = t306;

    // 0x1805c4c80: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t307;

    // 0x1805c4c8a: and edi, eax
    *(bytes<0>*)<sym> = t308;

    // 0x1805c4c8c: add edi, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t309;

    // 0x1805c4d70: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805c4d7a: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805c4d8f: mov qword ptr [rcx + rsi], rax
    *(uint8_t*)0x7fff001fed17 = 0xf3;
    *(uint8_t*)0x7fff001fed16 = 0x93;
    *(uint8_t*)0x7fff001fed15 = 0xcf;
    *(uint8_t*)0x7fff001fed14 = 0x2d;
    *(uint8_t*)0x7fff001fed13 = 0x4c;
    *(uint8_t*)0x7fff001fed12 = 0xe0;
    *(uint8_t*)0x7fff001fed11 = 0xc8;
    *(uint64_t*)0x7fff001fed10 = v6846;

    // 0x1805c4dc9: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805c4dd9: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805c4de5: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805c4df0: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xf0;
    *(uint8_t*)0x7fff001fee46 = 0x84;
    *(uint8_t*)0x7fff001fee45 = 0x6a;
    *(uint8_t*)0x7fff001fee44 = 0xf4;
    *(uint8_t*)0x7fff001fee43 = 0xb9;
    *(uint8_t*)0x7fff001fee42 = 0x8a;
    *(uint8_t*)0x7fff001fee41 = 0xc7;
    *(uint64_t*)0x7fff001fee40 = v7006;

    // 0x1805c4df4: mov qword ptr [r12 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t310;
    *(uint8_t*)0x7fff001fee7e = t311;
    *(uint8_t*)0x7fff001fee7d = t312;
    *(uint8_t*)0x7fff001fee7c = t313;
    *(uint8_t*)0x7fff001fee7b = t314;
    *(uint8_t*)0x7fff001fee7a = t315;
    *(uint8_t*)0x7fff001fee79 = t316;
    *(uint64_t*)0x7fff001fee78 = v6426;

    // 0x1805c4df9: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t317;
    *(uint8_t*)0x7fff001feebe = t318;
    *(uint8_t*)0x7fff001feebd = t319;
    *(uint8_t*)0x7fff001feebc = t320;
    *(uint8_t*)0x7fff001feebb = t321;
    *(uint8_t*)0x7fff001feeba = t322;
    *(uint8_t*)0x7fff001feeb9 = t323;
    *(uint64_t*)0x7fff001feeb8 = v6720;

    // 0x1805c4e09: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805c4ebc: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t324;
    *(uint8_t*)0x7fff001feec6 = t325;
    *(uint8_t*)0x7fff001feec5 = t326;
    *(uint8_t*)0x7fff001feec4 = t327;
    *(uint8_t*)0x7fff001feec3 = t328;
    *(uint8_t*)0x7fff001feec2 = t329;
    *(uint8_t*)0x7fff001feec1 = t330;
    *(uint64_t*)0x7fff001feec0 = v7325;

    // 0x1805c4fda: mov qword ptr [rsi + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x7f;
    *(uint8_t*)0x7fff001fef0c = 0xff;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x1f;
    *(uint8_t*)0x7fff001fef09 = 0xf1;
    *(uint64_t*)0x7fff001fef08 = v7607;

    // 0x1805c4fff: mov qword ptr [rsi + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t331;
    *(uint8_t*)0x7fff001fef66 = t332;
    *(uint8_t*)0x7fff001fef65 = t333;
    *(uint8_t*)0x7fff001fef64 = t334;
    *(uint8_t*)0x7fff001fef63 = t335;
    *(uint8_t*)0x7fff001fef62 = t336;
    *(uint8_t*)0x7fff001fef61 = t337;
    *(uint64_t*)0x7fff001fef60 = v7665;

    // 0x1805c5014: mov qword ptr [rsi + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t338;
    *(uint8_t*)0x7fff001fef7e = t339;
    *(uint8_t*)0x7fff001fef7d = t340;
    *(uint8_t*)0x7fff001fef7c = t341;
    *(uint8_t*)0x7fff001fef7b = t342;
    *(uint8_t*)0x7fff001fef7a = t343;
    *(uint8_t*)0x7fff001fef79 = t344;
    *(uint64_t*)0x7fff001fef78 = v7698;

    // 0x1805c502d: mov qword ptr [rsi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7733;

    // 0x1805c507c: mov qword ptr [rsi + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7832;

    // 0x1805c508d: mov qword ptr [rsi + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7851;

    // 0x1805c509e: mov qword ptr [rsi + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7864;

    // 0x1805c50ba: mov qword ptr [rsi + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v7887;

    // 0x180393dc1: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x3d;
    *(uint64_t*)0x7fff001fee38 = 0x180393dc6;

    // 0x180393dce: call 0x1801f4b40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x3d;
    *(uint64_t*)0x7fff001feff8 = 0x180393dd3;

    // 0x1801f4b40: push r15
    *(uint8_t*)0x7fff001feff7 = t345;
    *(uint8_t*)0x7fff001feff6 = t346;
    *(uint8_t*)0x7fff001feff5 = t347;
    *(uint8_t*)0x7fff001feff4 = t348;
    *(uint8_t*)0x7fff001feff3 = t349;
    *(uint8_t*)0x7fff001feff2 = t350;
    *(uint8_t*)0x7fff001feff1 = t351;
    *(uint64_t*)0x7fff001feff0 = v8088;

    // 0x1801f4b42: push r14
    *(uint8_t*)0x7fff001fefef = t352;
    *(uint8_t*)0x7fff001fefee = t353;
    *(uint8_t*)0x7fff001fefed = t354;
    *(uint8_t*)0x7fff001fefec = t355;
    *(uint8_t*)0x7fff001fefeb = t356;
    *(uint8_t*)0x7fff001fefea = t357;
    *(uint8_t*)0x7fff001fefe9 = t358;
    *(uint64_t*)0x7fff001fefe8 = v8092;

    // 0x1801f4b44: push r13
    *(uint8_t*)0x7fff001fefe7 = t359;
    *(uint8_t*)0x7fff001fefe6 = t360;
    *(uint8_t*)0x7fff001fefe5 = t361;
    *(uint8_t*)0x7fff001fefe4 = t362;
    *(uint8_t*)0x7fff001fefe3 = t363;
    *(uint8_t*)0x7fff001fefe2 = t364;
    *(uint8_t*)0x7fff001fefe1 = t365;
    *(uint64_t*)0x7fff001fefe0 = v8112;

    // 0x1801f4b46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8102;

    // 0x1801f4b48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t366;
    *(uint8_t*)0x7fff001fefd6 = t367;
    *(uint8_t*)0x7fff001fefd5 = t368;
    *(uint8_t*)0x7fff001fefd4 = t369;
    *(uint8_t*)0x7fff001fefd3 = t370;
    *(uint8_t*)0x7fff001fefd2 = t371;
    *(uint8_t*)0x7fff001fefd1 = t372;
    *(uint64_t*)0x7fff001fefd0 = v8108;

    // 0x1801f4b49: push rdi
    *(uint8_t*)0x7fff001fefcf = t373;
    *(uint8_t*)0x7fff001fefce = t374;
    *(uint8_t*)0x7fff001fefcd = t375;
    *(uint8_t*)0x7fff001fefcc = t376;
    *(uint8_t*)0x7fff001fefcb = t377;
    *(uint8_t*)0x7fff001fefca = t378;
    *(uint8_t*)0x7fff001fefc9 = t379;
    *(uint64_t*)0x7fff001fefc8 = v8066;

    // 0x1801f4b4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t380;
    *(uint8_t*)0x7fff001fefc6 = t381;
    *(uint8_t*)0x7fff001fefc5 = t382;
    *(uint8_t*)0x7fff001fefc4 = t383;
    *(uint8_t*)0x7fff001fefc3 = t384;
    *(uint8_t*)0x7fff001fefc2 = t385;
    *(uint8_t*)0x7fff001fefc1 = t386;
    *(uint64_t*)0x7fff001fefc0 = v8122;

    // 0x1801f4b4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t387;
    *(uint8_t*)0x7fff001fefbe = t388;
    *(uint8_t*)0x7fff001fefbd = t389;
    *(uint8_t*)0x7fff001fefbc = t390;
    *(uint8_t*)0x7fff001fefbb = t391;
    *(uint8_t*)0x7fff001fefba = t392;
    *(uint8_t*)0x7fff001fefb9 = t393;
    *(uint64_t*)0x7fff001fefb8 = v8100;

    // 0x1801f4b82: mov qword ptr [rsp + 0x28], r10
    *(uint8_t*)0x7fff001fef8f = t394;
    *(uint8_t*)0x7fff001fef8e = t395;
    *(uint8_t*)0x7fff001fef8d = t396;
    *(uint8_t*)0x7fff001fef8c = t397;
    *(uint8_t*)0x7fff001fef8b = t398;
    *(uint8_t*)0x7fff001fef8a = t399;
    *(uint8_t*)0x7fff001fef89 = t400;
    *(uint64_t*)0x7fff001fef88 = v8250;

    // 0x1801f4b91: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bc3: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f4bdc: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;
```
