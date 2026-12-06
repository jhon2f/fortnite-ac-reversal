# Devirtualized pseudocode — chain driver_140401bec

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140401bec` |
| seed | `0xd16809c31cda0a2a` |
| insns_emulated | `3429` |
| expected_insns | `761` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xbd41e7627547ef7a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 762 |
| raw mem_writes | 6100 |
| stmts after lifting | 1788 |
| constant-only writes before fold | 989 |
| constant-only writes after fold  | 989 |
| byte-stores coalesced | 88 |
| stmts killed by DCE | 457 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.37 |

## Final register state (meta.final_regs)

```
   rax = 0x4f8f7fbd42f9a8c
   rcx = 0x79990cadb762f377
   rdx = 0xbd41e7627547db54
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xbd41e7627547ef7c
```

## CSE common sub-expressions

```
    t1 = (v2849 - v2845)
    t2 = (v3713 ^ v3711)
    t3 = (v3715 * v3711)
    t4 = (v3726 >> 0x3c)
    t5 = (v3735 >> 0x20)
    t6 = (v3737 >> (zext<64>(extract<7:0>(v3728)) & 0x3f))
    t7 = (v3753 ^ v3751)
    t8 = (v3755 * v3751)
    t9 = (v3766 >> 0x3c)
   t10 = (v3775 >> 0x20)
   t11 = (v3777 >> (zext<64>(extract<7:0>(v3768)) & 0x3f))
   t12 = (v3744 ^ v3722)
   t13 = (v3791 * v3711)
   t14 = (v3784 ^ v3762)
   t15 = (v3802 * v3751)
   t16 = (v3809 ^ v3798)
   t17 = (v3820 ^ v3813)
   t18 = (v3831 ^ v3829)
   t19 = (v3833 * v3829)
   t20 = (v3844 >> 0x3c)
   t21 = (v3853 >> 0x20)
   t22 = (v3855 >> (zext<64>(extract<7:0>(v3846)) & 0x3f))
   t23 = (v3862 ^ v3840)
   t24 = (v3869 * v3829)
   t25 = (v3876 ^ v3798)
   t26 = (v3887 ^ v3880)
   t27 = (v3898 ^ v3896)
   t28 = (v3900 * v3896)
   t29 = (v3911 >> 0x3c)
   t30 = (v3920 >> 0x20)
   t31 = (v3922 >> (zext<64>(extract<7:0>(v3913)) & 0x3f))
   t32 = (v3889 | v3822)
   t33 = (v3929 ^ v3907)
   t34 = (v3943 * v3896)
   t35 = (v3950 ^ v3798)
   t36 = (v3961 ^ v3954)
   t37 = (v3963 | v3936)
   t38 = concat(0x0, ((v4013 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v4019)
   t40 = (v4042 ^ v4040)
   t41 = (v4044 * v4040)
   t42 = (v4055 >> 0x3c)
   t43 = (v4064 >> 0x20)
   t44 = (v4066 >> (zext<64>(extract<7:0>(v4057)) & 0x3f))
   t45 = (v4073 ^ v4051)
   t46 = (v4080 * v4040)
   t47 = (v4087 ^ v3798)
   t48 = (v4091 - v4098)
   t49 = (v4114 + v4106)
   t50 = (v4116 * v4027)
   t51 = (v4130 ^ v4128)
   t52 = (v4132 * v4128)
   t53 = (v4143 >> 0x3c)
   t54 = (v4152 >> 0x20)
   t55 = (v4154 >> (zext<64>(extract<7:0>(v4145)) & 0x3f))
   t56 = (v4124 + v4098)
   t57 = (v4161 ^ v4139)
   t58 = (v4176 * v4128)
   t59 = (v4189 ^ v4187)
   t60 = (v4191 * v4187)
   t61 = (v4202 >> 0x3c)
   t62 = (v4211 >> 0x20)
   t63 = (v4213 >> (zext<64>(extract<7:0>(v4204)) & 0x3f))
   t64 = (v4220 ^ v4198)
   t65 = (v4227 * v4187)
   t66 = (v4183 ^ v4234)
   t67 = (v4245 ^ v4238)
   t68 = (v4256 ^ v4254)
   t69 = (v4258 * v4254)
   t70 = (v4269 >> 0x3c)
   t71 = (v4278 >> 0x20)
   t72 = (v4280 >> (zext<64>(extract<7:0>(v4271)) & 0x3f))
   t73 = (v4287 ^ v4265)
   t74 = (v4294 * v4254)
   t75 = (v4301 ^ v4234)
   t76 = (v4314 ^ v4312)
   t77 = (v4316 * v4312)
   t78 = (v4327 >> 0x3c)
   t79 = (v4336 >> 0x20)
   t80 = (v4338 >> (zext<64>(extract<7:0>(v4329)) & 0x3f))
   t81 = (v4352 ^ v4305)
   t82 = (v4354 | v4247)
   t83 = (v4345 ^ v4323)
   t84 = (v4368 * v4312)
   t85 = (v4375 ^ v4234)
   t86 = (v4386 ^ v4379)
   t87 = (v4406 - v4168)
   t88 = (v4388 | v4361)
   t89 = concat(0x0, ((v4438 == 1) ? 0x1 : 0x0))
   t90 = (v3182 ^ v4464)
   t91 = (v4466 * v4464)
   t92 = (v4477 >> 0x3c)
   t93 = (v4486 >> 0x20)
   t94 = (v4488 >> (zext<64>(extract<7:0>(v4479)) & 0x3f))
   t95 = (v4495 ^ v4473)
   t96 = (v4502 * v4464)
   t97 = (v4509 ^ v4234)
   t98 = (v4513 - v4168)
   t99 = (v4536 + v4528)
  t100 = (v4778 - v4770)
  t101 = (v4973 - v4168)
  t102 = (v5007 + v4999)
  t103 = (v4770 + v3130)
  t104 = (v5088 - v5090)
  t105 = (v5080 ^ v5114)
  t106 = (v5116 - v5106)
  t107 = (v5092 - v5135)
  t108 = zext<?>(v5155)
  t109 = (v5156 + v5156)
  t110 = (v5114 + v5151)
  t111 = (v5171 - v5163)
  t112 = (v5194 >> 0x20)
  t113 = zext<?>(v5205)
  t114 = (v5235 * v5143)
  t115 = (v5106 + v5131)
  t116 = (v5246 + v5242)
  t117 = (v5114 & v5256)
  t118 = (v5173 & v5256)
  t119 = (v5196 >> 0x21)
  t120 = zext<?>(v5294)
  t121 = (v5175 & v5256)
  t122 = zext<?>(v5318)
  t123 = (v5303 - v5106)
  t124 = (v5327 - v5131)
  t125 = (v5319 << 0x21)
  t126 = (v5335 + v5343)
  t127 = (v5350 - v5242)
  t128 = (v5366 - v5242)
  t129 = (v5434 & v5419)
  t130 = (v5443 >> 0x16)
  t131 = (v5445 & v5419)
  t132 = (v5432 >> 0x2c)
  t133 = (0x4a069 + (v5729 + v5731))
  t134 = (v5919 - v5854)
  t135 = (v5929 + v5854)
  t136 = (v5987 - v5865)
  t137 = (v5997 + v5989)
  t138 = (v6047 * v5999)
  t139 = (v6057 - v6051)
  t140 = (v6073 + v6065)
  t141 = (v5999 - v6051)
  t142 = (v6051 + v5865)
  t143 = (v6121 + v6113)
  t144 = (v6154 - v5985)
  t145 = (v6039 - v5985)
  t146 = (v6049 * v6156)
  t147 = (v6164 - v6172)
  t148 = (v6184 + v6176)
  t149 = (v6172 + v5985)
  t150 = (v6196 - v6172)
  t151 = (v6382 * v4020)
  t152 = (v6372 - v6390)
  t153 = (v6402 + v6394)
  t154 = (v6424 + v6416)
  t155 = (v6446 + v6438)
  t156 = (v6460 + v5729)
  t157 = (v6488 + v6390)
  t158 = (v6536 + v6528)
  t159 = (v6538 + v5733)
  t160 = (v6696 * v6694)
  t161 = (v6702 >> 0x20)
  t162 = (v6711 >> 0x3c)
  t163 = (v6704 >> (zext<64>(extract<7:0>(v6713)) & 0x3f))
  t164 = (v6720 ^ v6698)
  t165 = (v6727 * v6694)
  t166 = (v6734 ^ v6692)
  t167 = concat(extract<63:8>(v6632), 0x0)
  t168 = (v6749 * v6738)
  t169 = (v6755 ^ v6692)
  t170 = (v6757 ^ v6751)
  t171 = (v6771 * v6738)
  t172 = (v6777 - v6773)
  t173 = extract<63:56>(v2048)
  t174 = extract<55:48>(v2048)
  t175 = extract<47:40>(v2048)
  t176 = extract<39:32>(v2048)
  t177 = extract<31:24>(v2048)
  t178 = extract<23:16>(v2048)
  t179 = extract<15:8>(v2048)
  t180 = extract<63:56>(v2050)
  t181 = extract<55:48>(v2050)
  t182 = extract<47:40>(v2050)
  t183 = extract<39:32>(v2050)
  t184 = extract<31:24>(v2050)
  t185 = extract<23:16>(v2050)
  t186 = extract<15:8>(v2050)
  t187 = extract<63:56>(v2054)
  t188 = extract<55:48>(v2054)
  t189 = extract<47:40>(v2054)
  t190 = extract<39:32>(v2054)
  t191 = extract<31:24>(v2054)
  t192 = extract<23:16>(v2054)
  t193 = extract<15:8>(v2054)
  t194 = extract<63:56>(v2058)
  t195 = extract<55:48>(v2058)
  t196 = extract<47:40>(v2058)
  t197 = extract<39:32>(v2058)
  t198 = extract<31:24>(v2058)
  t199 = extract<23:16>(v2058)
  t200 = extract<15:8>(v2058)
  t201 = extract<63:56>(v2056)
  t202 = extract<55:48>(v2056)
  t203 = extract<47:40>(v2056)
  t204 = extract<39:32>(v2056)
  t205 = extract<31:24>(v2056)
  t206 = extract<23:16>(v2056)
  t207 = extract<15:8>(v2056)
  t208 = extract<63:56>(v2051)
  t209 = extract<55:48>(v2051)
  t210 = extract<47:40>(v2051)
  t211 = extract<39:32>(v2051)
  t212 = extract<31:24>(v2051)
  t213 = extract<23:16>(v2051)
  t214 = extract<15:8>(v2051)
  t215 = extract<63:56>(v2053)
  t216 = extract<55:48>(v2053)
  t217 = extract<47:40>(v2053)
  t218 = extract<39:32>(v2053)
  t219 = extract<31:24>(v2053)
  t220 = extract<23:16>(v2053)
  t221 = extract<15:8>(v2053)
  t222 = extract<63:56>(v2055)
  t223 = extract<55:48>(v2055)
  t224 = extract<47:40>(v2055)
  t225 = extract<39:32>(v2055)
  t226 = extract<31:24>(v2055)
  t227 = extract<23:16>(v2055)
  t228 = extract<15:8>(v2055)
  t229 = extract<63:56>(v2057)
  t230 = extract<55:48>(v2057)
  t231 = extract<47:40>(v2057)
  t232 = extract<39:32>(v2057)
  t233 = extract<31:24>(v2057)
  t234 = extract<23:16>(v2057)
  t235 = extract<15:8>(v2057)
  t236 = extract<63:56>(v2403)
  t237 = extract<55:48>(v2403)
  t238 = extract<47:40>(v2403)
  t239 = extract<39:32>(v2403)
  t240 = extract<31:24>(v2403)
  t241 = extract<23:16>(v2403)
  t242 = extract<15:8>(v2403)
  t243 = extract<63:56>(v2059)
  t244 = extract<55:48>(v2059)
  t245 = extract<47:40>(v2059)
  t246 = extract<39:32>(v2059)
  t247 = extract<31:24>(v2059)
  t248 = extract<23:16>(v2059)
  t249 = extract<15:8>(v2059)
  t250 = extract<63:56>(v2049)
  t251 = extract<55:48>(v2049)
  t252 = extract<47:40>(v2049)
  t253 = extract<39:32>(v2049)
  t254 = extract<31:24>(v2049)
  t255 = extract<23:16>(v2049)
  t256 = extract<15:8>(v2049)
  t257 = extract<63:56>(v2845)
  t258 = extract<55:48>(v2845)
  t259 = extract<47:40>(v2845)
  t260 = extract<39:32>(v2845)
  t261 = extract<31:24>(v2845)
  t262 = extract<23:16>(v2845)
  t263 = extract<15:8>(v2845)
  t264 = extract<63:56>(v3143)
  t265 = extract<55:48>(v3143)
  t266 = extract<47:40>(v3143)
  t267 = extract<39:32>(v3143)
  t268 = extract<31:24>(v3143)
  t269 = extract<23:16>(v3143)
  t270 = extract<15:8>(v3143)
  t271 = extract<63:56>(v3156)
  t272 = extract<55:48>(v3156)
  t273 = extract<47:40>(v3156)
  t274 = extract<39:32>(v3156)
  t275 = extract<31:24>(v3156)
  t276 = extract<23:16>(v3156)
  t277 = extract<15:8>(v3156)
  t278 = extract<63:56>(v3199)
  t279 = extract<55:48>(v3199)
  t280 = extract<47:40>(v3199)
  t281 = extract<39:32>(v3199)
  t282 = extract<31:24>(v3199)
  t283 = extract<23:16>(v3199)
  t284 = extract<15:8>(v3199)
  t285 = extract<63:56>(v3212)
  t286 = extract<55:48>(v3212)
  t287 = extract<47:40>(v3212)
  t288 = extract<39:32>(v3212)
  t289 = extract<31:24>(v3212)
  t290 = extract<23:16>(v3212)
  t291 = extract<15:8>(v3212)
  t292 = extract<63:56>(v3225)
  t293 = extract<55:48>(v3225)
  t294 = extract<47:40>(v3225)
  t295 = extract<39:32>(v3225)
  t296 = extract<31:24>(v3225)
  t297 = extract<23:16>(v3225)
  t298 = extract<15:8>(v3225)
  t299 = extract<63:56>(v3238)
  t300 = extract<55:48>(v3238)
  t301 = extract<47:40>(v3238)
  t302 = extract<39:32>(v3238)
  t303 = extract<31:24>(v3238)
  t304 = extract<23:16>(v3238)
  t305 = extract<15:8>(v3238)
  t306 = (extract<31:0>(v4017) & 0x1)
  t307 = extract<63:56>(v4020)
  t308 = extract<55:48>(v4020)
  t309 = extract<47:40>(v4020)
  t310 = extract<39:32>(v4020)
  t311 = extract<31:24>(v4019)
  t312 = extract<23:16>(v4019)
  t313 = extract<15:8>(v4019)
  t314 = extract<63:56>(v5050)
  t315 = extract<55:48>(v5050)
  t316 = extract<47:40>(v5050)
  t317 = extract<39:32>(v5050)
  t318 = extract<31:24>(v5050)
  t319 = extract<23:16>(v5050)
  t320 = extract<15:8>(v5050)
  t321 = (0x400 & extract<31:0>(v5114))
  t322 = (extract<31:0>(v5198) & 0x6000)
  t323 = extract<63:56>(v5217)
  t324 = extract<55:48>(v5217)
  t325 = extract<47:40>(v5217)
  t326 = extract<39:32>(v5217)
  t327 = (v5265 - v5258)
  t328 = ((extract<31:0>(v5279) + 0x3000) + zext<?>(v5288))
  t329 = (v5265 - v5303)
  t330 = (v5294 - (v5205 + zext<?>(v5312)))
  t331 = extract<63:56>(v5400)
  t332 = extract<55:48>(v5400)
  t333 = extract<47:40>(v5400)
  t334 = extract<39:32>(v5400)
  t335 = extract<31:24>(v5400)
  t336 = extract<23:16>(v5400)
  t337 = extract<15:8>(v5400)
  t338 = extract<63:56>(v5733)
  t339 = extract<55:48>(v5733)
  t340 = extract<47:40>(v5733)
  t341 = extract<39:32>(v5733)
  t342 = extract<31:24>(v5733)
  t343 = extract<23:16>(v5733)
  t344 = extract<15:8>(v5733)
  t345 = extract<63:56>(v5748)
  t346 = extract<55:48>(v5748)
  t347 = extract<47:40>(v5748)
  t348 = extract<39:32>(v5748)
  t349 = extract<31:24>(v5748)
  t350 = extract<23:16>(v5748)
  t351 = extract<15:8>(v5748)
  t352 = extract<63:56>(v5933)
  t353 = extract<55:48>(v5933)
  t354 = extract<47:40>(v5933)
  t355 = extract<39:32>(v5933)
  t356 = extract<31:24>(v5933)
  t357 = extract<23:16>(v5933)
  t358 = extract<15:8>(v5933)
  t359 = extract<63:56>(v6135)
  t360 = extract<55:48>(v6135)
  t361 = extract<47:40>(v6135)
  t362 = extract<39:32>(v6135)
  t363 = extract<31:24>(v6135)
  t364 = extract<23:16>(v6135)
  t365 = extract<15:8>(v6135)
  t366 = extract<63:56>(v6232)
  t367 = extract<55:48>(v6232)
  t368 = extract<47:40>(v6232)
  t369 = extract<39:32>(v6232)
  t370 = extract<31:24>(v6232)
  t371 = extract<23:16>(v6232)
  t372 = extract<15:8>(v6232)
  t373 = extract<63:56>(v6602)
  t374 = extract<55:48>(v6602)
  t375 = extract<47:40>(v6602)
  t376 = extract<39:32>(v6602)
  t377 = extract<31:24>(v6602)
  t378 = extract<23:16>(v6602)
  t379 = extract<15:8>(v6602)
  t380 = extract<63:56>(v6632)
  t381 = extract<55:48>(v6632)
  t382 = extract<47:40>(v6632)
  t383 = extract<39:32>(v6632)
  t384 = extract<31:24>(v6632)
  t385 = extract<23:16>(v6632)
  t386 = extract<15:8>(v6632)
  t387 = extract<7:0>(v6773)
  t388 = (0x2 * extract<7:0>(v6773))
  t389 = (0x3 * extract<7:0>(v6773))
  t390 = (0x4 * extract<7:0>(v6773))
  t391 = (0x5 * extract<7:0>(v6773))
  t392 = (0x6 * extract<7:0>(v6773))
  t393 = (0x7 * extract<7:0>(v6773))
  t394 = (0x8 * extract<7:0>(v6773))
  t395 = (0x9 * extract<7:0>(v6773))
  t396 = (0xa * extract<7:0>(v6773))
  t397 = (0xb * extract<7:0>(v6773))
  t398 = (0xc * extract<7:0>(v6773))
  t399 = (0xd * extract<7:0>(v6773))
  t400 = (0xe * extract<7:0>(v6773))
  t401 = (0xf * extract<7:0>(v6773))
  t402 = (0x10 * extract<7:0>(v6773))
  t403 = (0x11 * extract<7:0>(v6773))
  t404 = (0x12 * extract<7:0>(v6773))
  t405 = (0x13 * extract<7:0>(v6773))
  t406 = (0x14 * extract<7:0>(v6773))
  t407 = (0x15 * extract<7:0>(v6773))
  t408 = (0x16 * extract<7:0>(v6773))
  t409 = (0x17 * extract<7:0>(v6773))
  t410 = (0x18 * extract<7:0>(v6773))
  t411 = (0x19 * extract<7:0>(v6773))
  t412 = (0x1a * extract<7:0>(v6773))
  t413 = (0x1b * extract<7:0>(v6773))
  t414 = (0x1c * extract<7:0>(v6773))
  t415 = (0x1d * extract<7:0>(v6773))
  t416 = (0x1e * extract<7:0>(v6773))
  t417 = (0x1f * extract<7:0>(v6773))
  t418 = (0x20 * extract<7:0>(v6773))
  t419 = (0x21 * extract<7:0>(v6773))
  t420 = (0x22 * extract<7:0>(v6773))
  t421 = (0x23 * extract<7:0>(v6773))
  t422 = (0x24 * extract<7:0>(v6773))
  t423 = (0x25 * extract<7:0>(v6773))
  t424 = (0x26 * extract<7:0>(v6773))
  t425 = (0x27 * extract<7:0>(v6773))
  t426 = (0x28 * extract<7:0>(v6773))
  t427 = (0x29 * extract<7:0>(v6773))
  t428 = (0x2a * extract<7:0>(v6773))
  t429 = (0x2b * extract<7:0>(v6773))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1402188cc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d17014: mov rbp, rsp
    rbp = v2770;

    // 0x141d1701e: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141d17026: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141d1705b: mov r15, qword ptr [r12 + 0x100]
    r15 = v2055;

    // 0x141d1706a: mov rax, rcx
    rax = v2847;

    // 0x141d1706d: sub rax, r15
    rax = t1;

    // 0x141d17077: imul rax, r10
    rax = v2851;

    // 0x141d170a5: imul rbx, r10
    rbx = v2902;

    // 0x141d17115: sub rcx, rsi
    rcx = v3035;

    // 0x141d17130: add rbx, rsi
    rbx = v3076;

    // 0x141d17133: add rbx, rdi
    rbx = v3084;

    // 0x141d17157: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x141d1715f: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x141d17168: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x141d1717d: mov r14, qword ptr [r12 + 0x88]
    r14 = v2058;

    // 0x141d17185: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x141d17194: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x141d1719c: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x141d171a8: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141d171b7: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141d171c6: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x141d171d9: sub rsi, rax
    rsi = v3184;

    // 0x141d171ec: mov r15, r11
    r15 = v2794;

    // 0x141d171f2: imul rcx, r10
    rcx = v3261;

    // 0x141d171f6: add rax, rcx
    rax = v3288;

    // 0x141d1720d: add rcx, rax
    rcx = v3292;

    // 0x141d17221: mov rdi, r13
    rdi = v3197;

    // 0x141d17224: xor rdi, rax
    rdi = v3341;

    // 0x141d1722b: mov rcx, rdi
    rcx = v3352;

    // 0x141d17232: mov r11, rdi
    r11 = v3352;

    // 0x141d17246: mov r9, r13
    r9 = v3197;

    // 0x141d17249: xor r9, r8
    r9 = v3381;

    // 0x141d17250: mov rcx, r9
    rcx = v3392;

    // 0x141d17257: mov rsi, r9
    rsi = v3392;

    // 0x141d17279: mov r8, r13
    r8 = v3197;

    // 0x141d1727c: xor r8, rdi
    r8 = v3443;

    // 0x141d17283: mov rcx, r8
    rcx = v3454;

    // 0x141d1728a: mov rax, r8
    rax = v3454;

    // 0x141d172a8: mov r8, r13
    r8 = v3197;

    // 0x141d172ab: xor r8, rdi
    r8 = v3501;

    // 0x141d172b2: mov rcx, r8
    rcx = v3512;

    // 0x141d172b9: mov r9, r8
    r9 = v3512;

    // 0x141d17311: mov r9, r13
    r9 = v3197;

    // 0x141d17314: xor r9, r8
    r9 = v3621;

    // 0x141d1731b: mov rcx, r9
    rcx = v3632;

    // 0x141d17322: mov r11, r9
    r11 = v3632;

    // 0x141d1735b: mov r8, r14
    r8 = v3182;

    // 0x141d1735e: xor r8, rdi
    r8 = t2;

    // 0x141d17361: imul r8, rdi
    r8 = t3;

    // 0x141d17365: mov rcx, r8
    rcx = v3722;

    // 0x141d17368: shr rcx, 0x3c
    rcx = t4;

    // 0x141d1736c: mov rsi, r8
    rsi = v3722;

    // 0x141d1736f: shr rsi, 0x20
    rsi = t5;

    // 0x141d17373: shr rsi, cl
    rsi = t6;

    // 0x141d17380: mov r11, r14
    r11 = v3182;

    // 0x141d17383: xor r11, r9
    r11 = t7;

    // 0x141d17386: imul r11, r9
    r11 = t8;

    // 0x141d1738a: mov rcx, r11
    rcx = v3762;

    // 0x141d1738d: shr rcx, 0x3c
    rcx = t9;

    // 0x141d17391: mov rbx, r11
    rbx = v3762;

    // 0x141d17394: shr rbx, 0x20
    rbx = t10;

    // 0x141d17398: shr rbx, cl
    rbx = t11;

    // 0x141d1739b: xor rsi, r8
    rsi = t12;

    // 0x141d1739e: imul rsi, rdi
    rsi = t13;

    // 0x141d173a2: xor rbx, r11
    rbx = t14;

    // 0x141d173a5: imul rbx, r9
    rbx = t15;

    // 0x141d173a9: xor rbx, rsi
    rbx = t16;

    // 0x141d173b6: xor rdi, rbx
    rdi = t17;

    // 0x141d173c3: mov r9, r14
    r9 = v3182;

    // 0x141d173c6: xor r9, r8
    r9 = t18;

    // 0x141d173c9: imul r9, r8
    r9 = t19;

    // 0x141d173cd: mov rcx, r9
    rcx = v3840;

    // 0x141d173d0: shr rcx, 0x3c
    rcx = t20;

    // 0x141d173d4: mov r11, r9
    r11 = v3840;

    // 0x141d173d7: shr r11, 0x20
    r11 = t21;

    // 0x141d173db: shr r11, cl
    r11 = t22;

    // 0x141d173de: xor r11, r9
    r11 = t23;

    // 0x141d173e1: imul r11, r8
    r11 = t24;

    // 0x141d173e5: xor r11, rsi
    r11 = t25;

    // 0x141d173f2: xor r8, r11
    r8 = t26;

    // 0x141d173ff: mov r11, r14
    r11 = v3182;

    // 0x141d17402: xor r11, r9
    r11 = t27;

    // 0x141d17405: imul r11, r9
    r11 = t28;

    // 0x141d17409: mov rcx, r11
    rcx = v3907;

    // 0x141d1740c: shr rcx, 0x3c
    rcx = t29;

    // 0x141d17410: mov rbx, r11
    rbx = v3907;

    // 0x141d17413: shr rbx, 0x20
    rbx = t30;

    // 0x141d17417: shr rbx, cl
    rbx = t31;

    // 0x141d1741a: or r8, rdi
    r8 = t32;

    // 0x141d1741d: xor rbx, r11
    rbx = t33;

    // 0x141d17420: imul rbx, r9
    rbx = t34;

    // 0x141d17424: xor rbx, rsi
    rbx = t35;

    // 0x141d17431: xor rcx, rbx
    rcx = t36;

    // 0x141d1744c: sub rdi, rax
    rdi = v3994;

    // 0x141d1744f: imul rdi, rdx
    rdi = v3996;

    // 0x141d17453: or rcx, r8
    rcx = t37;

    // 0x141d1745b: sete cl
    rcx = t38;

    // 0x141d1745e: and ecx, r10d
    rcx = t39;

    // 0x141d17461: mov rdx, rcx
    rdx = v4020;

    // 0x141d17472: mov r9, r14
    r9 = v3182;

    // 0x141d17475: xor r9, r8
    r9 = t40;

    // 0x141d17478: imul r9, r8
    r9 = t41;

    // 0x141d1747c: mov rcx, r9
    rcx = v4051;

    // 0x141d1747f: shr rcx, 0x3c
    rcx = t42;

    // 0x141d17483: mov r10, r9
    r10 = v4051;

    // 0x141d17486: shr r10, 0x20
    r10 = t43;

    // 0x141d1748a: shr r10, cl
    r10 = t44;

    // 0x141d1748d: xor r10, r9
    r10 = t45;

    // 0x141d17490: imul r10, r8
    r10 = t46;

    // 0x141d17494: xor r10, rsi
    r10 = t47;

    // 0x141d17497: add rdi, rax
    rdi = v4004;

    // 0x141d1749a: sub r10, rdi
    r10 = t48;

    // 0x141d174a7: add r8, r10
    r8 = t49;

    // 0x141d174aa: imul r8, rdx
    r8 = t50;

    // 0x141d174b8: mov rsi, r14
    rsi = v3182;

    // 0x141d174bb: xor rsi, rax
    rsi = t51;

    // 0x141d174be: imul rsi, rax
    rsi = t52;

    // 0x141d174c2: mov rcx, rsi
    rcx = v4139;

    // 0x141d174c5: shr rcx, 0x3c
    rcx = t53;

    // 0x141d174c9: mov r9, rsi
    r9 = v4139;

    // 0x141d174cc: shr r9, 0x20
    r9 = t54;

    // 0x141d174d0: shr r9, cl
    r9 = t55;

    // 0x141d174d3: add r8, rdi
    r8 = t56;

    // 0x141d174d6: xor r9, rsi
    r9 = t57;

    // 0x141d174d9: imul r9, rax
    r9 = t58;

    // 0x141d174e7: mov rdi, r14
    rdi = v3182;

    // 0x141d174ea: xor rdi, rsi
    rdi = t59;

    // 0x141d174ed: imul rdi, rsi
    rdi = t60;

    // 0x141d174f1: mov rcx, rdi
    rcx = v4198;

    // 0x141d174f4: shr rcx, 0x3c
    rcx = t61;

    // 0x141d174f8: mov rax, rdi
    rax = v4198;

    // 0x141d174fb: shr rax, 0x20
    rax = t62;

    // 0x141d174ff: shr rax, cl
    rax = t63;

    // 0x141d17502: xor rax, rdi
    rax = t64;

    // 0x141d17505: imul rax, rsi
    rax = t65;

    // 0x141d17509: xor r9, rax
    r9 = t66;

    // 0x141d17516: xor rsi, r9
    rsi = t67;

    // 0x141d17523: mov r10, r14
    r10 = v3182;

    // 0x141d17526: xor r10, r9
    r10 = t68;

    // 0x141d17529: imul r10, r9
    r10 = t69;

    // 0x141d1752d: mov rcx, r10
    rcx = v4265;

    // 0x141d17530: shr rcx, 0x3c
    rcx = t70;

    // 0x141d17534: mov rdi, r10
    rdi = v4265;

    // 0x141d17537: shr rdi, 0x20
    rdi = t71;

    // 0x141d1753b: shr rdi, cl
    rdi = t72;

    // 0x141d1753e: xor rdi, r10
    rdi = t73;

    // 0x141d17541: imul rdi, r9
    rdi = t74;

    // 0x141d17545: xor rdi, rax
    rdi = t75;

    // 0x141d17552: mov r10, r14
    r10 = v3182;

    // 0x141d17555: xor r10, r9
    r10 = t76;

    // 0x141d17558: imul r10, r9
    r10 = t77;

    // 0x141d1755c: mov rcx, r10
    rcx = v4323;

    // 0x141d1755f: shr rcx, 0x3c
    rcx = t78;

    // 0x141d17563: mov r11, r10
    r11 = v4323;

    // 0x141d17566: shr r11, 0x20
    r11 = t79;

    // 0x141d1756a: shr r11, cl
    r11 = t80;

    // 0x141d17577: xor rcx, rdi
    rcx = t81;

    // 0x141d1757a: or rcx, rsi
    rcx = t82;

    // 0x141d1757d: xor r11, r10
    r11 = t83;

    // 0x141d17580: imul r11, r9
    r11 = t84;

    // 0x141d17584: xor r11, rax
    r11 = t85;

    // 0x141d17591: xor rsi, r11
    rsi = t86;

    // 0x141d17594: mov r9, qword ptr [rbp - 0x10]
    r9 = v2931;

    // 0x141d175a8: sub rdi, r8
    rdi = t87;

    // 0x141d175b6: or rsi, rcx
    rsi = t88;

    // 0x141d175be: sete cl
    rcx = t89;

    // 0x141d175c4: mov rbx, rcx
    rbx = v4444;

    // 0x141d175d5: xor r14, rdx
    r14 = t90;

    // 0x141d175d8: imul r14, rdx
    r14 = t91;

    // 0x141d175dc: mov rcx, r14
    rcx = v4473;

    // 0x141d175df: shr rcx, 0x3c
    rcx = t92;

    // 0x141d175e3: mov r9, r14
    r9 = v4473;

    // 0x141d175e6: shr r9, 0x20
    r9 = t93;

    // 0x141d175ea: shr r9, cl
    r9 = t94;

    // 0x141d175ed: xor r9, r14
    r9 = t95;

    // 0x141d175f0: imul r9, rdx
    r9 = t96;

    // 0x141d175f4: xor r9, rax
    r9 = t97;

    // 0x141d175f7: sub r9, r8
    r9 = t98;

    // 0x141d175fa: sub r9, rdi
    r9 = v4520;

    // 0x141d17607: add rsi, r9
    rsi = t99;

    // 0x141d17614: mov r9, r13
    r9 = v3197;

    // 0x141d17617: xor r9, rdx
    r9 = v4546;

    // 0x141d1761e: mov rcx, r9
    rcx = v4557;

    // 0x141d17625: mov rax, r9
    rax = v4557;

    // 0x141d1763c: mov r11, r13
    r11 = v3197;

    // 0x141d1763f: xor r11, r10
    r11 = v4593;

    // 0x141d17646: mov rcx, r11
    rcx = v4604;

    // 0x141d1764d: mov r9, r11
    r9 = v4604;

    // 0x141d1766f: mov r10, r13
    r10 = v3197;

    // 0x141d17672: xor r10, rdx
    r10 = v4655;

    // 0x141d17679: mov rcx, r10
    rcx = v4666;

    // 0x141d17680: mov r11, r10
    r11 = v4666;

    // 0x141d176b9: mov r10, qword ptr [rbp - 0x18]
    r10 = v3024;

    // 0x141d176c8: add r14, r8
    r14 = v4168;

    // 0x141d176d5: sub rdx, r14
    rdx = t100;

    // 0x141d176f7: mov r10, r13
    r10 = v3197;

    // 0x141d176fe: xor r10, r9
    r10 = v4821;

    // 0x141d17705: mov rcx, r10
    rcx = v4843;

    // 0x141d1770c: mov r11, r10
    r11 = v4843;

    // 0x141d1773d: mov r11, r9
    r11 = v4906;

    // 0x141d1774a: mov r10, r13
    r10 = v3197;

    // 0x141d1774d: xor r10, r9
    r10 = v4915;

    // 0x141d17754: mov rcx, r10
    rcx = v4926;

    // 0x141d1775b: mov r12, r10
    r12 = v4926;

    // 0x141d1776f: mov rax, r12
    rax = v4966;

    // 0x141d17772: sub rax, r8
    rax = t101;

    // 0x141d17775: sub rax, rdi
    rax = v4975;

    // 0x141d17778: sub rax, rsi
    rax = v4983;

    // 0x141d1777b: sub rax, rdx
    rax = v4991;

    // 0x141d17788: add rcx, rax
    rcx = t102;

    // 0x141d1778b: add r14, qword ptr [rbp - 0x60]
    r14 = t103;

    // 0x141d1778f: add r14, rdx
    r14 = v5017;

    // 0x141d17796: mov r13, r11
    r13 = v4913;

    // 0x141d1779d: add r14, rcx
    r14 = v5025;

    // 0x141d177be: mov r11, qword ptr [rbp - 0x28]
    r11 = v3143;

    // 0x141d177c2: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3199;

    // 0x141d177c6: sub r11, rbx
    r11 = t104;

    // 0x141d177c9: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3693;

    // 0x141d177d1: add rbx, rcx
    rbx = v5090;

    // 0x141d177d4: mov r10, qword ptr [rbp - 0x88]
    r10 = v3225;

    // 0x141d177db: xor rax, r10
    rax = t105;

    // 0x141d177de: sub rax, rbx
    rax = t106;

    // 0x141d177e1: imul rax, qword ptr [rbp - 0x58]
    rax = v5123;

    // 0x141d177e6: add rcx, rax
    rcx = v5131;

    // 0x141d177e9: sub r11, rcx
    r11 = t107;

    // 0x141d177ec: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3169;

    // 0x141d177f2: and ecx, r10d
    rcx = t108;

    // 0x141d177f5: add rcx, rcx
    rcx = t109;

    // 0x141d177f8: lea rdx, [r10 + rdi]
    rdx = t110;

    // 0x141d177fc: mov rsi, rdx
    rsi = v5171;

    // 0x141d177ff: sub rdx, rcx
    rdx = t111;

    // 0x141d17802: mov r9, rdi
    r9 = v5151;

    // 0x141d17809: mov r8, rdi
    r8 = v5185;

    // 0x141d1780c: mov rcx, r10
    rcx = v5114;

    // 0x141d1780f: mov rdi, r10
    rdi = v5114;

    // 0x141d17812: shr rcx, 0x20
    rcx = t112;

    // 0x141d17816: and ecx, r8d
    rcx = t113;

    // 0x141d17819: mov r14, rcx
    r14 = v5206;

    // 0x141d1781c: mov r8, qword ptr [rbp - 0x48]
    r8 = v4020;

    // 0x141d17820: or r8, qword ptr [rbp - 0x40]
    r8 = v5215;

    // 0x141d17828: or r8, qword ptr [rbp - 0x38]
    r8 = v5217;

    // 0x141d1782c: imul r8, r11
    r8 = t114;

    // 0x141d17830: lea rcx, [rbx + rax]
    rcx = t115;

    // 0x141d17834: add rcx, r8
    rcx = t116;

    // 0x141d17841: and r10, r15
    r10 = t117;

    // 0x141d17844: and rsi, r15
    rsi = t118;

    // 0x141d1784b: shr rdi, 0x21
    rdi = t119;

    // 0x141d17852: adc edi, r9d
    rdi = t120;

    // 0x141d17855: and rdx, r15
    rdx = t121;

    // 0x141d1785b: sbb edi, r14d
    rdi = t122;

    // 0x141d1785e: sub rdx, rbx
    rdx = t123;

    // 0x141d17861: sub rdx, rax
    rdx = t124;

    // 0x141d17864: shl rdi, 0x21
    rdi = t125;

    // 0x141d17868: add rdx, rdi
    rdx = t126;

    // 0x141d1786b: sub rdx, r8
    rdx = t127;

    // 0x141d1786e: mov rax, r11
    rax = v5143;

    // 0x141d17871: sub rax, r8
    rax = t128;

    // 0x141d17879: add rcx, rdx
    rcx = v5248;

    // 0x141d1787c: sub rax, rdx
    rax = v5368;

    // 0x141d17883: add rax, rcx
    rax = v5380;

    // 0x141d1788f: mov r11, qword ptr [rbp - 0x30]
    r11 = v3197;

    // 0x141d17893: mov rbx, r11
    rbx = v5421;

    // 0x141d17899: mov r14, qword ptr [rbp - 0x90]
    r14 = v3212;

    // 0x141d178a0: mov rsi, r14
    rsi = v5432;

    // 0x141d178a3: and rsi, rdx
    rsi = t129;

    // 0x141d178a6: mov r10, r14
    r10 = v5432;

    // 0x141d178a9: shr r10, 0x16
    r10 = t130;

    // 0x141d178ad: and r10, rdx
    r10 = t131;

    // 0x141d178b0: mov rcx, r11
    rcx = v5421;

    // 0x141d178c2: mov r13, rsi
    r13 = v5436;

    // 0x141d178c9: mov rdx, r10
    rdx = v5452;

    // 0x141d178d0: mov rax, rdx
    rax = v5494;

    // 0x141d178db: mov r15, r13
    r15 = v5507;

    // 0x141d178e2: add r15, rsi
    r15 = v5488;

    // 0x141d178e5: mov r9, r15
    r9 = v5520;

    // 0x141d178e8: add r15, rax
    r15 = v5500;

    // 0x141d17905: add rdi, r15
    rdi = v5554;

    // 0x141d17910: add rax, rax
    rax = v5566;

    // 0x141d17913: mov r15, rdi
    r15 = v5556;

    // 0x141d17916: sub rdi, rax
    rdi = v5556;

    // 0x141d1791d: shr r14, 0x2c
    r14 = t132;

    // 0x141d17932: mov rbx, r15
    rbx = v5608;

    // 0x141d17939: mov rcx, r8
    rcx = v5547;

    // 0x141d1796c: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3092;

    // 0x141d17973: mov r9, qword ptr [rbp - 0x98]
    r9 = v3322;

    // 0x141d17988: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5050;

    // 0x141d1798c: lea r9, [rdx + rsi + 0x4a069]
    r9 = t133;

    // 0x141d17994: mov r14, qword ptr [rbp - 0x78]
    r14 = v2673;

    // 0x141d1799b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5400;

    // 0x141d179eb: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3278;

    // 0x141d17a15: mov r13, qword ptr [rbp - 0x68]
    r13 = v4913;

    // 0x141d17a19: or rdi, r13
    rdi = v5903;

    // 0x141d17a1c: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3156;

    // 0x141d17a23: sub r10, rcx
    r10 = t134;

    // 0x141d17a26: imul r10, rdi
    r10 = v5921;

    // 0x141d17a2a: add r10, rcx
    r10 = t135;

    // 0x141d17a31: mov r10, qword ptr [rbp - 0x30]
    r10 = v3197;

    // 0x141d17a38: imul r10, rdi
    r10 = v5954;

    // 0x141d17a46: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2845;

    // 0x141d17a4d: mov rdi, rbx
    rdi = v5985;

    // 0x141d17a50: sub rdi, rax
    rdi = t136;

    // 0x141d17a5d: add rcx, rdi
    rcx = t137;

    // 0x141d17a64: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2813;

    // 0x141d17a6b: or r10, r8
    r10 = v6007;

    // 0x141d17a6e: mov r15, qword ptr [rbp - 0x38]
    r15 = v4444;

    // 0x141d17a72: or r10, r15
    r10 = v6023;

    // 0x141d17a75: or r10, qword ptr [rbp - 0x20]
    r10 = v5217;

    // 0x141d17a80: mov rdi, r10
    rdi = v6032;

    // 0x141d17a83: mov r11, r10
    r11 = v6032;

    // 0x141d17a86: imul rdi, rcx
    rdi = t138;

    // 0x141d17a8a: mov r8, rsi
    r8 = v6039;

    // 0x141d17a90: sub r8, rdi
    r8 = t139;

    // 0x141d17a9d: add r10, r8
    r10 = t140;

    // 0x141d17aa0: sub rcx, rdi
    rcx = t141;

    // 0x141d17aa3: add rdi, rax
    rdi = t142;

    // 0x141d17aa6: mov r8, qword ptr [rbp - 0x10]
    r8 = v4788;

    // 0x141d17aae: sub rcx, r10
    rcx = v6083;

    // 0x141d17ab1: add rdi, r10
    rdi = v6091;

    // 0x141d17abe: add rax, rdi
    rax = t143;

    // 0x141d17ac5: add rax, rcx
    rax = v6123;

    // 0x141d17acf: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3238;

    // 0x141d17ad6: sub rdi, rbx
    rdi = t144;

    // 0x141d17ad9: sub rsi, rbx
    rsi = t145;

    // 0x141d17adc: imul r11, rdi
    r11 = t146;

    // 0x141d17ae0: sub rsi, r11
    rsi = t147;

    // 0x141d17aed: add rax, rsi
    rax = t148;

    // 0x141d17af0: lea rcx, [r11 + rbx]
    rcx = t149;

    // 0x141d17af4: mov rsi, rdi
    rsi = v6156;

    // 0x141d17af7: sub rsi, r11
    rsi = t150;

    // 0x141d17afe: mov rbx, r8
    rbx = v6099;

    // 0x141d17b01: add rcx, rax
    rcx = v6194;

    // 0x141d17b04: sub rsi, rax
    rsi = v6198;

    // 0x141d17b0b: add rsi, rcx
    rsi = v6212;

    // 0x141d17b1f: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3577;

    // 0x141d17b29: mov r10, qword ptr [rbp - 0x40]
    r10 = v4416;

    // 0x141d17b34: sub r12, rax
    r12 = v6269;

    // 0x141d17b48: add rsi, rax
    rsi = v6295;

    // 0x141d17b5c: add rax, rcx
    rax = v6313;

    // 0x141d17b70: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3693;

    // 0x141d17b90: add rsi, rcx
    rsi = v6358;

    // 0x141d17b93: imul rsi, qword ptr [rbp - 0x58]
    rsi = v6360;

    // 0x141d17ba8: imul rdi, qword ptr [rbp - 0x48]
    rdi = t151;

    // 0x141d17bad: sub rcx, rdi
    rcx = t152;

    // 0x141d17bba: add r8, rcx
    r8 = t153;

    // 0x141d17bc1: sub rcx, r8
    rcx = v6394;

    // 0x141d17bce: add r10, rcx
    r10 = t154;

    // 0x141d17bd5: sub rcx, r10
    rcx = v6416;

    // 0x141d17be2: add r11, rcx
    r11 = t155;

    // 0x141d17be9: sub rcx, r11
    rcx = v6438;

    // 0x141d17bec: add rcx, rdx
    rcx = t156;

    // 0x141d17bf3: add rax, qword ptr [rbp - 0xd8]
    rax = v3184;

    // 0x141d17bfd: add rax, rdi
    rax = t157;

    // 0x141d17c00: add rax, r8
    rax = v6496;

    // 0x141d17c03: add rax, r10
    rax = v6504;

    // 0x141d17c06: add rax, r11
    rax = v6512;

    // 0x141d17c09: add rax, rcx
    rax = v6520;

    // 0x141d17c16: add rcx, rax
    rcx = t158;

    // 0x141d17c19: add rcx, r9
    rcx = t159;

    // 0x141d17c1c: mov r12, r14
    r12 = v5735;

    // 0x141d17c26: pop rbp
    rbp = v2057;

    // 0x1403e7f5c: mov rsp, r12
    rsp = v6554;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5748;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5933;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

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
    rax = v5966;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6135;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6232;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v6582;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v6582;

    // 0x140016112: imul r9, r8
    r9 = t160;

    // 0x140016116: mov r10, r9
    r10 = v6698;

    // 0x140016119: shr r10, 0x20
    r10 = t161;

    // 0x14001611d: mov rcx, r9
    rcx = v6698;

    // 0x140016120: shr rcx, 0x3c
    rcx = t162;

    // 0x140016124: shr r10, cl
    r10 = t163;

    // 0x140016127: xor r10, r9
    r10 = t164;

    // 0x14001612a: imul r10, r8
    r10 = t165;

    // 0x14001612e: xor r10, rax
    r10 = t166;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t167;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t168;

    // 0x140016155: xor rcx, rax
    rcx = t169;

    // 0x140016158: xor rcx, rdx
    rcx = t170;

    // 0x140016165: imul rax, r10
    rax = t171;

    // 0x140016170: sub rdx, rax
    rdx = t172;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t173;
    *(uint8_t*)0x7fff001fee4e = t174;
    *(uint8_t*)0x7fff001fee4d = t175;
    *(uint8_t*)0x7fff001fee4c = t176;
    *(uint8_t*)0x7fff001fee4b = t177;
    *(uint8_t*)0x7fff001fee4a = t178;
    *(uint8_t*)0x7fff001fee49 = t179;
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
    *(uint8_t*)0x7fff001fee77 = t180;
    *(uint8_t*)0x7fff001fee76 = t181;
    *(uint8_t*)0x7fff001fee75 = t182;
    *(uint8_t*)0x7fff001fee74 = t183;
    *(uint8_t*)0x7fff001fee73 = t184;
    *(uint8_t*)0x7fff001fee72 = t185;
    *(uint8_t*)0x7fff001fee71 = t186;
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
    *(uint8_t*)0x7fff001fee97 = t187;
    *(uint8_t*)0x7fff001fee96 = t188;
    *(uint8_t*)0x7fff001fee95 = t189;
    *(uint8_t*)0x7fff001fee94 = t190;
    *(uint8_t*)0x7fff001fee93 = t191;
    *(uint8_t*)0x7fff001fee92 = t192;
    *(uint8_t*)0x7fff001fee91 = t193;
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
    *(uint8_t*)0x7fff001feecf = t194;
    *(uint8_t*)0x7fff001feece = t195;
    *(uint8_t*)0x7fff001feecd = t196;
    *(uint8_t*)0x7fff001feecc = t197;
    *(uint8_t*)0x7fff001feecb = t198;
    *(uint8_t*)0x7fff001feeca = t199;
    *(uint8_t*)0x7fff001feec9 = t200;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t201;
    *(uint8_t*)0x7fff001fee26 = t202;
    *(uint8_t*)0x7fff001fee25 = t203;
    *(uint8_t*)0x7fff001fee24 = t204;
    *(uint8_t*)0x7fff001fee23 = t205;
    *(uint8_t*)0x7fff001fee22 = t206;
    *(uint8_t*)0x7fff001fee21 = t207;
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
    *(uint8_t*)0x7fff001fef2f = t208;
    *(uint8_t*)0x7fff001fef2e = t209;
    *(uint8_t*)0x7fff001fef2d = t210;
    *(uint8_t*)0x7fff001fef2c = t211;
    *(uint8_t*)0x7fff001fef2b = t212;
    *(uint8_t*)0x7fff001fef2a = t213;
    *(uint8_t*)0x7fff001fef29 = t214;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t215;
    *(uint8_t*)0x7fff001fef3e = t216;
    *(uint8_t*)0x7fff001fef3d = t217;
    *(uint8_t*)0x7fff001fef3c = t218;
    *(uint8_t*)0x7fff001fef3b = t219;
    *(uint8_t*)0x7fff001fef3a = t220;
    *(uint8_t*)0x7fff001fef39 = t221;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t222;
    *(uint8_t*)0x7fff001fef46 = t223;
    *(uint8_t*)0x7fff001fef45 = t224;
    *(uint8_t*)0x7fff001fef44 = t225;
    *(uint8_t*)0x7fff001fef43 = t226;
    *(uint8_t*)0x7fff001fef42 = t227;
    *(uint8_t*)0x7fff001fef41 = t228;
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
    *(uint8_t*)0x7fff001fef67 = t229;
    *(uint8_t*)0x7fff001fef66 = t230;
    *(uint8_t*)0x7fff001fef65 = t231;
    *(uint8_t*)0x7fff001fef64 = t232;
    *(uint8_t*)0x7fff001fef63 = t233;
    *(uint8_t*)0x7fff001fef62 = t234;
    *(uint8_t*)0x7fff001fef61 = t235;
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
    *(uint8_t*)0x7fff001fef97 = t236;
    *(uint8_t*)0x7fff001fef96 = t237;
    *(uint8_t*)0x7fff001fef95 = t238;
    *(uint8_t*)0x7fff001fef94 = t239;
    *(uint8_t*)0x7fff001fef93 = t240;
    *(uint8_t*)0x7fff001fef92 = t241;
    *(uint8_t*)0x7fff001fef91 = t242;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t243;
    *(uint8_t*)0x7fff001fef9e = t244;
    *(uint8_t*)0x7fff001fef9d = t245;
    *(uint8_t*)0x7fff001fef9c = t246;
    *(uint8_t*)0x7fff001fef9b = t247;
    *(uint8_t*)0x7fff001fef9a = t248;
    *(uint8_t*)0x7fff001fef99 = t249;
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
    *(uint8_t*)0x7fff001fefb7 = t250;
    *(uint8_t*)0x7fff001fefb6 = t251;
    *(uint8_t*)0x7fff001fefb5 = t252;
    *(uint8_t*)0x7fff001fefb4 = t253;
    *(uint8_t*)0x7fff001fefb3 = t254;
    *(uint8_t*)0x7fff001fefb2 = t255;
    *(uint8_t*)0x7fff001fefb1 = t256;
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

    // 0x140401c03: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1402188dd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1402188ee: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d17013: push rbp
    *(uint8_t*)0x7fff001fee37 = t229;
    *(uint8_t*)0x7fff001fee36 = t230;
    *(uint8_t*)0x7fff001fee35 = t231;
    *(uint8_t*)0x7fff001fee34 = t232;
    *(uint8_t*)0x7fff001fee33 = t233;
    *(uint8_t*)0x7fff001fee32 = t234;
    *(uint8_t*)0x7fff001fee31 = t235;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d1703a: cmp r11, rax
    *(bytes<0>*)<sym> = 0x64c71481afdf1f5;

    // 0x141d17040: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2813;

    // 0x141d17054: cmp r11, rax
    *(bytes<0>*)<sym> = 0x64c71481afdf1f6;

    // 0x141d17070: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = t257;
    *(uint8_t*)0x7fff001fed86 = t258;
    *(uint8_t*)0x7fff001fed85 = t259;
    *(uint8_t*)0x7fff001fed84 = t260;
    *(uint8_t*)0x7fff001fed83 = t261;
    *(uint8_t*)0x7fff001fed82 = t262;
    *(uint8_t*)0x7fff001fed81 = t263;
    *(uint64_t*)0x7fff001fed80 = v2845;

    // 0x141d170b5: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xf55316d981c14032;

    // 0x141d170bb: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2931;

    // 0x141d170c5: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x141d170ea: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe228b28273e59f8d;

    // 0x141d170ed: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141d170fe: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe228b28273e59f8e;

    // 0x141d17129: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3024;

    // 0x141d17136: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0xcb;
    *(uint8_t*)0x7fff001fed96 = 0xa8;
    *(uint8_t*)0x7fff001fed95 = 0xfe;
    *(uint8_t*)0x7fff001fed94 = 0x35;
    *(uint8_t*)0x7fff001fed93 = 0x9f;
    *(uint8_t*)0x7fff001fed92 = 0x43;
    *(uint8_t*)0x7fff001fed91 = 0xfd;
    *(uint64_t*)0x7fff001fed90 = v3092;

    // 0x141d1715b: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0xe4;
    *(uint8_t*)0x7fff001fedd6 = 0x4d;
    *(uint8_t*)0x7fff001fedd5 = 0x5c;
    *(uint8_t*)0x7fff001fedd4 = 0x16;
    *(uint8_t*)0x7fff001fedd3 = 0x39;
    *(uint8_t*)0x7fff001fedd2 = 0x3;
    *(uint8_t*)0x7fff001fedd1 = 0xcc;
    *(uint64_t*)0x7fff001fedd0 = v3130;

    // 0x141d17164: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t264;
    *(uint8_t*)0x7fff001fee0e = t265;
    *(uint8_t*)0x7fff001fee0d = t266;
    *(uint8_t*)0x7fff001fee0c = t267;
    *(uint8_t*)0x7fff001fee0b = t268;
    *(uint8_t*)0x7fff001fee0a = t269;
    *(uint8_t*)0x7fff001fee09 = t270;
    *(uint64_t*)0x7fff001fee08 = v3143;

    // 0x141d1716d: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t271;
    *(uint8_t*)0x7fff001fed7e = t272;
    *(uint8_t*)0x7fff001fed7d = t273;
    *(uint8_t*)0x7fff001fed7c = t274;
    *(uint8_t*)0x7fff001fed7b = t275;
    *(uint8_t*)0x7fff001fed7a = t276;
    *(uint8_t*)0x7fff001fed79 = t277;
    *(uint64_t*)0x7fff001fed78 = v3156;

    // 0x141d17179: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3169;

    // 0x141d1718d: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3184;

    // 0x141d171a4: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t278;
    *(uint8_t*)0x7fff001fedb6 = t279;
    *(uint8_t*)0x7fff001fedb5 = t280;
    *(uint8_t*)0x7fff001fedb4 = t281;
    *(uint8_t*)0x7fff001fedb3 = t282;
    *(uint8_t*)0x7fff001fedb2 = t283;
    *(uint8_t*)0x7fff001fedb1 = t284;
    *(uint64_t*)0x7fff001fedb0 = v3199;

    // 0x141d171b0: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t285;
    *(uint8_t*)0x7fff001feda6 = t286;
    *(uint8_t*)0x7fff001feda5 = t287;
    *(uint8_t*)0x7fff001feda4 = t288;
    *(uint8_t*)0x7fff001feda3 = t289;
    *(uint8_t*)0x7fff001feda2 = t290;
    *(uint8_t*)0x7fff001feda1 = t291;
    *(uint64_t*)0x7fff001feda0 = v3212;

    // 0x141d171bf: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t292;
    *(uint8_t*)0x7fff001fedae = t293;
    *(uint8_t*)0x7fff001fedad = t294;
    *(uint8_t*)0x7fff001fedac = t295;
    *(uint8_t*)0x7fff001fedab = t296;
    *(uint8_t*)0x7fff001fedaa = t297;
    *(uint8_t*)0x7fff001feda9 = t298;
    *(uint64_t*)0x7fff001feda8 = v3225;

    // 0x141d171ce: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t299;
    *(uint8_t*)0x7fff001fed6e = t300;
    *(uint8_t*)0x7fff001fed6d = t301;
    *(uint8_t*)0x7fff001fed6c = t302;
    *(uint8_t*)0x7fff001fed6b = t303;
    *(uint8_t*)0x7fff001fed6a = t304;
    *(uint8_t*)0x7fff001fed69 = t305;
    *(uint64_t*)0x7fff001fed68 = v3238;

    // 0x141d17210: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x1;
    *(uint8_t*)0x7fff001fed99 = 0x60;
    *(uint64_t*)0x7fff001fed98 = v3322;

    // 0x141d172ea: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x59;
    *(uint8_t*)0x7fff001fed8e = 0x71;
    *(uint8_t*)0x7fff001fed8d = 0xc;
    *(uint8_t*)0x7fff001fed8c = 0x26;
    *(uint8_t*)0x7fff001fed8b = 0xa6;
    *(uint8_t*)0x7fff001fed8a = 0xc2;
    *(uint8_t*)0x7fff001fed89 = 0x26;
    *(uint64_t*)0x7fff001fed88 = v3577;

    // 0x141d17340: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x527142e14add7265;

    // 0x141d1734d: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3693;

    // 0x141d1743e: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3976;

    // 0x141d1745e: and ecx, r10d
    *(bytes<0>*)<sym> = t306;

    // 0x141d17464: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t307;
    *(uint8_t*)0x7fff001fedee = t308;
    *(uint8_t*)0x7fff001feded = t309;
    *(uint8_t*)0x7fff001fedec = t310;
    *(uint8_t*)0x7fff001fedeb = t311;
    *(uint8_t*)0x7fff001fedea = t312;
    *(uint8_t*)0x7fff001fede9 = t313;
    *(uint64_t*)0x7fff001fede8 = v4020;

    // 0x141d175ae: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4416;

    // 0x141d175c7: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4444;

    // 0x141d176b2: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x6c;
    *(uint8_t*)0x7fff001fedc6 = 0xb7;
    *(uint8_t*)0x7fff001fedc5 = 0xee;
    *(uint8_t*)0x7fff001fedc4 = 0x16;
    *(uint8_t*)0x7fff001fedc3 = 0x95;
    *(uint8_t*)0x7fff001fedc2 = 0xd1;
    *(uint8_t*)0x7fff001fedc1 = 0xae;
    *(uint64_t*)0x7fff001fedc0 = v3278;

    // 0x141d176c0: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x141d176dc: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4788;

    // 0x141d176fa: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3197;

    // 0x141d1772a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5b46b25bd3e0532f;

    // 0x141d17799: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4913;

    // 0x141d177a0: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t314;
    *(uint8_t*)0x7fff001fee1e = t315;
    *(uint8_t*)0x7fff001fee1d = t316;
    *(uint8_t*)0x7fff001fee1c = t317;
    *(uint8_t*)0x7fff001fee1b = t318;
    *(uint8_t*)0x7fff001fee1a = t319;
    *(uint8_t*)0x7fff001fee19 = t320;
    *(uint64_t*)0x7fff001fee18 = v5050;

    // 0x141d177f2: and ecx, r10d
    *(bytes<0>*)<sym> = t321;

    // 0x141d17816: and ecx, r8d
    *(bytes<0>*)<sym> = t322;

    // 0x141d17824: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t323;
    *(uint8_t*)0x7fff001fee16 = t324;
    *(uint8_t*)0x7fff001fee15 = t325;
    *(uint8_t*)0x7fff001fee14 = t326;
    *(uint8_t*)0x7fff001fee13 = t311;
    *(uint8_t*)0x7fff001fee12 = t312;
    *(uint8_t*)0x7fff001fee11 = t313;
    *(uint64_t*)0x7fff001fee10 = v5217;

    // 0x141d1784f: cmp rsi, r10
    *(bytes<0>*)<sym> = t327;

    // 0x141d17852: adc edi, r9d
    *(bytes<0>*)<sym> = t328;

    // 0x141d17858: cmp rsi, rdx
    *(bytes<0>*)<sym> = t329;

    // 0x141d1785b: sbb edi, r14d
    *(bytes<0>*)<sym> = t330;

    // 0x141d17886: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t331;
    *(uint8_t*)0x7fff001fee0e = t332;
    *(uint8_t*)0x7fff001fee0d = t333;
    *(uint8_t*)0x7fff001fee0c = t334;
    *(uint8_t*)0x7fff001fee0b = t335;
    *(uint8_t*)0x7fff001fee0a = t336;
    *(uint8_t*)0x7fff001fee09 = t337;
    *(uint64_t*)0x7fff001fee08 = v5400;

    // 0x141d1794a: cmp rsi, r9
    *(bytes<0>*)<sym> = v5488;

    // 0x141d1795c: cmp r8, r9
    *(bytes<0>*)<sym> = v5547;

    // 0x141d1797a: mov qword ptr [rdx + rsi], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v5716;

    // 0x141d17998: mov qword ptr [r14], r9
    *(uint8_t*)0x7fff001fee47 = t338;
    *(uint8_t*)0x7fff001fee46 = t339;
    *(uint8_t*)0x7fff001fee45 = t340;
    *(uint8_t*)0x7fff001fee44 = t341;
    *(uint8_t*)0x7fff001fee43 = t342;
    *(uint8_t*)0x7fff001fee42 = t343;
    *(uint8_t*)0x7fff001fee41 = t344;
    *(uint64_t*)0x7fff001fee40 = v5733;

    // 0x141d1799f: mov qword ptr [r14 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t345;
    *(uint8_t*)0x7fff001fee4e = t346;
    *(uint8_t*)0x7fff001fee4d = t347;
    *(uint8_t*)0x7fff001fee4c = t348;
    *(uint8_t*)0x7fff001fee4b = t349;
    *(uint8_t*)0x7fff001fee4a = t350;
    *(uint8_t*)0x7fff001fee49 = t351;
    *(uint64_t*)0x7fff001fee48 = v5748;

    // 0x141d179b9: cmp ebx, 0x7cbbf913
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d179ce: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d17a2d: mov qword ptr [r14 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t352;
    *(uint8_t*)0x7fff001fee76 = t353;
    *(uint8_t*)0x7fff001fee75 = t354;
    *(uint8_t*)0x7fff001fee74 = t355;
    *(uint8_t*)0x7fff001fee73 = t356;
    *(uint8_t*)0x7fff001fee72 = t357;
    *(uint8_t*)0x7fff001fee71 = t358;
    *(uint64_t*)0x7fff001fee70 = v5933;

    // 0x141d17a3f: mov qword ptr [r14 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5966;

    // 0x141d17ac8: mov qword ptr [r14 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t359;
    *(uint8_t*)0x7fff001fef46 = t360;
    *(uint8_t*)0x7fff001fef45 = t361;
    *(uint8_t*)0x7fff001fef44 = t362;
    *(uint8_t*)0x7fff001fef43 = t363;
    *(uint8_t*)0x7fff001fef42 = t364;
    *(uint8_t*)0x7fff001fef41 = t365;
    *(uint64_t*)0x7fff001fef40 = v6135;

    // 0x141d17b0e: mov qword ptr [r14 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t366;
    *(uint8_t*)0x7fff001fefb6 = t367;
    *(uint8_t*)0x7fff001fefb5 = t368;
    *(uint8_t*)0x7fff001fefb4 = t369;
    *(uint8_t*)0x7fff001fefb3 = t370;
    *(uint8_t*)0x7fff001fefb2 = t371;
    *(uint8_t*)0x7fff001fefb1 = t372;
    *(uint64_t*)0x7fff001fefb0 = v6232;

    // 0x141d17b5f: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x45;
    *(uint8_t*)0x7fff001fefde = 0x64;
    *(uint8_t*)0x7fff001fefdd = 0xfe;
    *(uint8_t*)0x7fff001fefdc = 0x88;
    *(uint8_t*)0x7fff001fefdb = 0x5e;
    *(uint8_t*)0x7fff001fefda = 0xfa;
    *(uint8_t*)0x7fff001fefd9 = 0xdf;
    *(uint64_t*)0x7fff001fefd8 = v6325;

    // 0x1403e7f5f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x7f;
    *(uint64_t*)0x7fff001fee38 = 0x1403e7f64;

    // 0x1403e7f6c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x7f;
    *(uint64_t*)0x7fff001feff8 = 0x1403e7f70;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t373;
    *(uint8_t*)0x7fff001feff6 = t374;
    *(uint8_t*)0x7fff001feff5 = t375;
    *(uint8_t*)0x7fff001feff4 = t376;
    *(uint8_t*)0x7fff001feff3 = t377;
    *(uint8_t*)0x7fff001feff2 = t378;
    *(uint8_t*)0x7fff001feff1 = t379;
    *(uint64_t*)0x7fff001feff0 = v6602;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t380;
    *(uint8_t*)0x7fff001fefee = t381;
    *(uint8_t*)0x7fff001fefed = t382;
    *(uint8_t*)0x7fff001fefec = t383;
    *(uint8_t*)0x7fff001fefeb = t384;
    *(uint8_t*)0x7fff001fefea = t385;
    *(uint8_t*)0x7fff001fefe9 = t386;
    *(uint64_t*)0x7fff001fefe8 = v6632;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0xbd41e7627547db54: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t387;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t387;

    // 0xbd41e7627547db56: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t388;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t388;

    // 0xbd41e7627547db58: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t389;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t389;

    // 0xbd41e7627547db5a: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t390;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t390;

    // 0xbd41e7627547db5c: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t391;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t391;

    // 0xbd41e7627547db5e: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t392;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t392;

    // 0xbd41e7627547db60: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t393;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t393;

    // 0xbd41e7627547db62: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t394;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t394;

    // 0xbd41e7627547db64: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t395;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t395;

    // 0xbd41e7627547db66: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t396;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t396;

    // 0xbd41e7627547db68: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t397;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t397;

    // 0xbd41e7627547db6a: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t398;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t398;

    // 0xbd41e7627547db6c: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t399;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t399;

    // 0xbd41e7627547db6e: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t400;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t400;

    // 0xbd41e7627547db70: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t401;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t401;

    // 0xbd41e7627547db72: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t402;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t402;

    // 0xbd41e7627547db74: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t403;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t403;

    // 0xbd41e7627547db76: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t404;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t404;

    // 0xbd41e7627547db78: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t405;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t405;

    // 0xbd41e7627547db7a: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t406;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t406;

    // 0xbd41e7627547db7c: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t407;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t407;

    // 0xbd41e7627547db7e: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t408;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t408;

    // 0xbd41e7627547db80: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t409;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t409;

    // 0xbd41e7627547db82: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t410;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t410;

    // 0xbd41e7627547db84: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t411;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t411;

    // 0xbd41e7627547db86: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t412;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t412;

    // 0xbd41e7627547db88: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t413;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t413;

    // 0xbd41e7627547db8a: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t414;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t414;

    // 0xbd41e7627547db8c: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t415;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t415;

    // 0xbd41e7627547db8e: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t416;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t416;

    // 0xbd41e7627547db90: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t417;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t417;

    // 0xbd41e7627547db92: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t418;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t418;

    // 0xbd41e7627547db94: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t419;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t419;

    // 0xbd41e7627547db96: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t420;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t420;

    // 0xbd41e7627547db98: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t421;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t421;

    // 0xbd41e7627547db9a: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t422;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t422;

    // 0xbd41e7627547db9c: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t423;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t423;

    // 0xbd41e7627547db9e: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t424;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t424;

    // 0xbd41e7627547dba0: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t425;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t425;

    // 0xbd41e7627547dba2: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t426;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t426;

    // 0xbd41e7627547dba4: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t427;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t427;

    // 0xbd41e7627547dba6: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t428;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t428;

    // 0xbd41e7627547dba8: add byte ptr [rax], al
    *(uint8_t*)0x4f8f7fbd42f9a8c = t429;
    *(uint8_t*)0x4f8f7fbd42f9a8c = t429;
```
