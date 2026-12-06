# Devirtualized pseudocode — chain driver_14042a367

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042a367` |
| seed | `0x9f7a479e35668fc8` |
| insns_emulated | `4000` |
| expected_insns | `851` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xacb141101a6bd174` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 863 |
| raw mem_writes | 7164 |
| stmts after lifting | 8027 |
| constant-only writes before fold | 7214 |
| constant-only writes after fold  | 7214 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 6622 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7fff001ff090
   rdx = 0xb8bf5c6d055c350d
   r12 = 0x0
   r13 = 0x7fff001ff090
   rsp = 0x7fff001fef88
   rip = 0xacb141101a6bd176
```

## CSE common sub-expressions

```
    t1 = (v3762 + v3743)
    t2 = (v3923 ^ v3921)
    t3 = (v3927 * v3921)
    t4 = (v3938 >> 0x3c)
    t5 = (v3947 >> 0x20)
    t6 = (v3949 >> (zext<64>(extract<7:0>(v3940)) & 0x3f))
    t7 = (v3956 ^ v3934)
    t8 = (v3972 ^ v3970)
    t9 = (v3974 * v3970)
   t10 = (v3985 >> 0x3c)
   t11 = (v3994 >> 0x20)
   t12 = (v3996 >> (zext<64>(extract<7:0>(v3987)) & 0x3f))
   t13 = (v3963 * v3921)
   t14 = (v4003 ^ v3981)
   t15 = (v4014 * v3970)
   t16 = (v4010 ^ v4021)
   t17 = (v4034 ^ v4032)
   t18 = (v4036 * v4032)
   t19 = (v4047 >> 0x3c)
   t20 = (v4056 >> 0x20)
   t21 = (v4058 >> (zext<64>(extract<7:0>(v4049)) & 0x3f))
   t22 = (v4072 ^ v4025)
   t23 = (v4065 ^ v4043)
   t24 = (v4081 * v4032)
   t25 = (v4088 ^ v4021)
   t26 = (v4099 ^ v4092)
   t27 = (v4101 | v4074)
   t28 = (v4117 ^ v4115)
   t29 = (v4130 * v4115)
   t30 = (v4141 >> 0x3c)
   t31 = (v4150 >> 0x20)
   t32 = (v4152 >> (zext<64>(extract<7:0>(v4143)) & 0x3f))
   t33 = (v4159 ^ v4137)
   t34 = (v4166 * v4115)
   t35 = (v4173 ^ v4021)
   t36 = (v4184 ^ v4177)
   t37 = (v4186 | v4108)
   t38 = concat(0x0, ((v4236 == 1) ? 0x1 : 0x0))
   t39 = (v4391 ^ v4389)
   t40 = (v4393 * v4389)
   t41 = (v4404 >> 0x3c)
   t42 = (v4413 >> 0x20)
   t43 = (v4415 >> (zext<64>(extract<7:0>(v4406)) & 0x3f))
   t44 = (v4422 ^ v4400)
   t45 = (v4429 * v4389)
   t46 = (v4436 ^ v4021)
   t47 = (v4476 + v4468)
   t48 = (v4947 ^ v4945)
   t49 = (v4949 * v4945)
   t50 = (v4960 >> 0x3c)
   t51 = (v4969 >> 0x20)
   t52 = (v4971 >> (zext<64>(extract<7:0>(v4962)) & 0x3f))
   t53 = (v4978 ^ v4956)
   t54 = (v4995 * v4945)
   t55 = (v5008 ^ v5006)
   t56 = (v5010 * v5006)
   t57 = (v5021 >> 0x3c)
   t58 = (v5030 >> 0x20)
   t59 = (v5032 >> (zext<64>(extract<7:0>(v5023)) & 0x3f))
   t60 = (v5039 ^ v5017)
   t61 = (v5046 * v5006)
   t62 = (v5053 ^ v5002)
   t63 = (v5064 ^ v5057)
   t64 = (v5075 ^ v5073)
   t65 = (v5077 * v5073)
   t66 = (v5088 >> 0x3c)
   t67 = (v5097 >> 0x20)
   t68 = (v5099 >> (zext<64>(extract<7:0>(v5090)) & 0x3f))
   t69 = (v5106 ^ v5084)
   t70 = (v5113 * v5073)
   t71 = (v5120 ^ v5002)
   t72 = (v5131 ^ v5124)
   t73 = (v5133 | v5066)
   t74 = concat(0x1eea43, ((v5197 == 1) ? 0x1 : 0x0))
   t75 = (v5203 ^ v5201)
   t76 = (v5205 * v5201)
   t77 = (v5216 >> 0x3c)
   t78 = (v5225 >> 0x20)
   t79 = (v5227 >> (zext<64>(extract<7:0>(v5218)) & 0x3f))
   t80 = (v5234 ^ v5212)
   t81 = (v5248 * v5201)
   t82 = (v5255 ^ v5002)
   t83 = concat(0x0, ((v5281 == 1) ? 0x1 : 0x0))
   t84 = (v4327 ^ v5285)
   t85 = (v5287 * v5285)
   t86 = (v5298 >> 0x3c)
   t87 = (v5307 >> 0x20)
   t88 = (v5309 >> (zext<64>(extract<7:0>(v5300)) & 0x3f))
   t89 = (v5316 ^ v5294)
   t90 = (v5332 * v5285)
   t91 = (v5339 ^ v5002)
   t92 = (v5382 + v5374)
   t93 = (v5539 * v5541)
   t94 = (v5730 * v5732)
   t95 = (v5734 + v5738)
   t96 = (v5740 - v5713)
   t97 = (v5760 * v5732)
   t98 = (v5762 + v5738)
   t99 = (v5766 - v5713)
  t100 = (v5794 - v5713)
  t101 = (v5732 + v5738)
  t102 = (v5820 - v5713)
  t103 = concat(0x1a1b4f23f40ea6, ((v4236 == 0) ? 0x1 : 0x0))
  t104 = concat(0x1a1b4f23f40ea6, (((v4236 == 0) ? 0x1 : 0x0) | 0x1))
  t105 = concat(0x1a1b4f23f40ea6, ((((v4236 == 0) ? 0x1 : 0x0) | 0x1) & 0x89))
  t106 = zext<?>(v6058)
  t107 = (v6068 * v6061)
  t108 = (v6074 + v6070)
  t109 = zext<?>(v6147)
  t110 = zext<?>(v6150)
  t111 = zext<?>(v6158)
  t112 = zext<?>(v6169)
  t113 = zext<?>(v6174)
  t114 = zext<?>(v6182)
  t115 = zext<?>(v6191)
  t116 = zext<?>(v6194)
  t117 = zext<?>(v6203)
  t118 = (v6211 >> 0x16)
  t119 = (v6220 >> 0x15)
  t120 = zext<?>(v6231)
  t121 = concat(0x0, ((v6248 == 1) ? 0x1 : 0x0))
  t122 = concat(0x0, (((~(v6265) & ~(v6269)) == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v6290)
  t124 = zext<?>(v6301)
  t125 = zext<?>(v6306)
  t126 = zext<?>(v6314)
  t127 = zext<?>(v6323)
  t128 = zext<?>(v6332)
  t129 = (v6324 << 0x16)
  t130 = (v6204 | v6340)
  t131 = (v6222 >> 0x2c)
  t132 = (v6354 >> 0x2b)
  t133 = zext<?>(v6370)
  t134 = concat(0x0, ((v6387 == 1) ? 0x1 : 0x0))
  t135 = concat(0x0, ((v6407 == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v6411)
  t137 = zext<?>(v6419)
  t138 = concat(0x0, (((~(v6436) & ~(v6440)) == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v6544)
  t140 = zext<?>(v6553)
  t141 = concat(0x0, ((v6574 == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v6578)
  t143 = zext<?>(v6586)
  t144 = zext<?>(v6594)
  t145 = zext<?>(v6602)
  t146 = zext<?>(v6611)
  t147 = (v6620 & v6347)
  t148 = zext<?>(v6629)
  t149 = (v6630 << 0x2c)
  t150 = (v6622 - v6645)
  t151 = (v6647 + v6638)
  t152 = (v6677 * v6679)
  t153 = (v6681 - v6669)
  t154 = (v6699 - v6669)
  t155 = (v6679 - v6669)
  t156 = (v6788 - v6786)
  t157 = (v6798 + v6790)
  t158 = extract<63:56>(v2048)
  t159 = extract<55:48>(v2048)
  t160 = extract<47:40>(v2048)
  t161 = extract<39:32>(v2048)
  t162 = extract<31:24>(v2048)
  t163 = extract<23:16>(v2048)
  t164 = extract<15:8>(v2048)
  t165 = extract<63:56>(v2050)
  t166 = extract<55:48>(v2050)
  t167 = extract<47:40>(v2050)
  t168 = extract<39:32>(v2050)
  t169 = extract<31:24>(v2050)
  t170 = extract<23:16>(v2050)
  t171 = extract<15:8>(v2050)
  t172 = extract<63:56>(v2054)
  t173 = extract<55:48>(v2054)
  t174 = extract<47:40>(v2054)
  t175 = extract<39:32>(v2054)
  t176 = extract<31:24>(v2054)
  t177 = extract<23:16>(v2054)
  t178 = extract<15:8>(v2054)
  t179 = extract<63:56>(v2058)
  t180 = extract<55:48>(v2058)
  t181 = extract<47:40>(v2058)
  t182 = extract<39:32>(v2058)
  t183 = extract<31:24>(v2058)
  t184 = extract<23:16>(v2058)
  t185 = extract<15:8>(v2058)
  t186 = extract<63:56>(v2056)
  t187 = extract<55:48>(v2056)
  t188 = extract<47:40>(v2056)
  t189 = extract<39:32>(v2056)
  t190 = extract<31:24>(v2056)
  t191 = extract<23:16>(v2056)
  t192 = extract<15:8>(v2056)
  t193 = extract<63:56>(v2051)
  t194 = extract<55:48>(v2051)
  t195 = extract<47:40>(v2051)
  t196 = extract<39:32>(v2051)
  t197 = extract<31:24>(v2051)
  t198 = extract<23:16>(v2051)
  t199 = extract<15:8>(v2051)
  t200 = extract<63:56>(v2053)
  t201 = extract<55:48>(v2053)
  t202 = extract<47:40>(v2053)
  t203 = extract<39:32>(v2053)
  t204 = extract<31:24>(v2053)
  t205 = extract<23:16>(v2053)
  t206 = extract<15:8>(v2053)
  t207 = extract<63:56>(v2055)
  t208 = extract<55:48>(v2055)
  t209 = extract<47:40>(v2055)
  t210 = extract<39:32>(v2055)
  t211 = extract<31:24>(v2055)
  t212 = extract<23:16>(v2055)
  t213 = extract<15:8>(v2055)
  t214 = extract<63:56>(v2057)
  t215 = extract<55:48>(v2057)
  t216 = extract<47:40>(v2057)
  t217 = extract<39:32>(v2057)
  t218 = extract<31:24>(v2057)
  t219 = extract<23:16>(v2057)
  t220 = extract<15:8>(v2057)
  t221 = extract<63:56>(v2403)
  t222 = extract<55:48>(v2403)
  t223 = extract<47:40>(v2403)
  t224 = extract<39:32>(v2403)
  t225 = extract<31:24>(v2403)
  t226 = extract<23:16>(v2403)
  t227 = extract<15:8>(v2403)
  t228 = extract<63:56>(v2059)
  t229 = extract<55:48>(v2059)
  t230 = extract<47:40>(v2059)
  t231 = extract<39:32>(v2059)
  t232 = extract<31:24>(v2059)
  t233 = extract<23:16>(v2059)
  t234 = extract<15:8>(v2059)
  t235 = extract<63:56>(v2049)
  t236 = extract<55:48>(v2049)
  t237 = extract<47:40>(v2049)
  t238 = extract<39:32>(v2049)
  t239 = extract<31:24>(v2049)
  t240 = extract<23:16>(v2049)
  t241 = extract<15:8>(v2049)
  t242 = extract<63:56>(v3764)
  t243 = extract<55:48>(v3764)
  t244 = extract<47:40>(v3764)
  t245 = extract<39:32>(v3764)
  t246 = extract<31:24>(v3764)
  t247 = extract<23:16>(v3764)
  t248 = extract<15:8>(v3764)
  t249 = extract<63:56>(v3925)
  t250 = extract<55:48>(v3925)
  t251 = extract<47:40>(v3925)
  t252 = extract<39:32>(v3925)
  t253 = extract<31:24>(v3925)
  t254 = extract<23:16>(v3925)
  t255 = extract<15:8>(v3925)
  t256 = extract<63:56>(v4262)
  t257 = extract<55:48>(v4262)
  t258 = extract<47:40>(v4262)
  t259 = extract<39:32>(v4262)
  t260 = extract<31:24>(v4262)
  t261 = extract<23:16>(v4262)
  t262 = extract<15:8>(v4262)
  t263 = extract<63:56>(v4275)
  t264 = extract<55:48>(v4275)
  t265 = extract<47:40>(v4275)
  t266 = extract<39:32>(v4275)
  t267 = extract<31:24>(v4275)
  t268 = extract<23:16>(v4275)
  t269 = extract<15:8>(v4275)
  t270 = extract<63:56>(v4301)
  t271 = extract<55:48>(v4301)
  t272 = extract<47:40>(v4301)
  t273 = extract<39:32>(v4301)
  t274 = extract<31:24>(v4301)
  t275 = extract<23:16>(v4301)
  t276 = extract<15:8>(v4301)
  t277 = extract<63:56>(v4314)
  t278 = extract<55:48>(v4314)
  t279 = extract<47:40>(v4314)
  t280 = extract<39:32>(v4314)
  t281 = extract<31:24>(v4314)
  t282 = extract<23:16>(v4314)
  t283 = extract<15:8>(v4314)
  t284 = extract<63:56>(v4329)
  t285 = extract<55:48>(v4329)
  t286 = extract<47:40>(v4329)
  t287 = extract<39:32>(v4329)
  t288 = extract<31:24>(v4329)
  t289 = extract<23:16>(v4329)
  t290 = extract<15:8>(v4329)
  t291 = ((v4236 == 0) ? 0x1 : 0x0)
  t292 = extract<63:56>(v4440)
  t293 = extract<55:48>(v4440)
  t294 = extract<47:40>(v4440)
  t295 = extract<39:32>(v4440)
  t296 = extract<31:24>(v4440)
  t297 = extract<23:16>(v4440)
  t298 = extract<15:8>(v4440)
  t299 = (v5259 - v5266)
  t300 = ((((v4236 == 0) ? 0x1 : 0x0) | 0x1) & 0x89)
  t301 = zext<?>(v6057)
  t302 = extract<63:56>(v6117)
  t303 = extract<55:48>(v6117)
  t304 = extract<47:40>(v6117)
  t305 = extract<39:32>(v6117)
  t306 = extract<31:24>(v6117)
  t307 = extract<23:16>(v6117)
  t308 = extract<15:8>(v6117)
  t309 = extract<63:56>(v6132)
  t310 = extract<55:48>(v6132)
  t311 = extract<47:40>(v6132)
  t312 = extract<39:32>(v6132)
  t313 = extract<31:24>(v6132)
  t314 = extract<23:16>(v6132)
  t315 = extract<15:8>(v6132)
  t316 = extract<31:0>(v6115)
  t317 = (v6147 & 0x14fdc2)
  t318 = (v6150 + v6150)
  t319 = extract<31:0>((v6115 + v6167))
  t320 = (v6169 & 0x3fffff)
  t321 = -(v6158)
  t322 = extract<31:0>((v6115 + v6183))
  t323 = (v6191 + 0x34fdc2)
  t324 = (v6194 & 0x3fffff)
  t325 = (extract<31:0>(v6224) & 0x1e2913)
  t326 = (v6174 - 0x34fdc2)
  t327 = (v6203 - v6174)
  t328 = (extract<31:0>(v6213) + extract<31:0>(v6254))
  t329 = extract<31:0>((v6291 + v6299))
  t330 = (v6301 & 0x3fffff)
  t331 = (v6301 - v6231)
  t332 = (v6314 - extract<31:0>(v6271))
  t333 = (0x3fffff & v6323)
  t334 = (extract<31:0>(v6363) & 0xc542a)
  t335 = (v6306 - 0xf1489)
  t336 = (v6290 & 0x3fffff)
  t337 = (extract<31:0>(v6409) & extract<31:0>(v6254))
  t338 = (v6411 | extract<31:0>(v6393))
  t339 = (v6332 - v6306)
  t340 = extract<63:56>(v6490)
  t341 = extract<55:48>(v6490)
  t342 = extract<47:40>(v6490)
  t343 = extract<39:32>(v6490)
  t344 = extract<31:24>(v6490)
  t345 = extract<23:16>(v6490)
  t346 = extract<15:8>(v6490)
  t347 = extract<63:56>(v6529)
  t348 = extract<55:48>(v6529)
  t349 = extract<47:40>(v6529)
  t350 = extract<39:32>(v6529)
  t351 = extract<31:24>(v6529)
  t352 = extract<23:16>(v6529)
  t353 = extract<15:8>(v6529)
  t354 = (v6231 + extract<31:0>(v6271))
  t355 = -(v6544)
  t356 = (v6553 & 0x3fffff)
  t357 = (extract<31:0>(v6576) & extract<31:0>(v6271))
  t358 = (v6578 | extract<31:0>(v6542))
  t359 = (v6586 | v6370)
  t360 = (v6419 + extract<31:0>(v6356))
  t361 = (v6602 - v6594)
  t362 = (v6611 + 0xe2a15)
  t363 = extract<63:56>(v6767)
  t364 = extract<55:48>(v6767)
  t365 = extract<47:40>(v6767)
  t366 = extract<39:32>(v6767)
  t367 = extract<31:24>(v6767)
  t368 = extract<23:16>(v6767)
  t369 = extract<15:8>(v6767)
  t370 = extract<63:56>(v7147)
  t371 = extract<55:48>(v7147)
  t372 = extract<47:40>(v7147)
  t373 = extract<39:32>(v7147)
  t374 = extract<31:24>(v7147)
  t375 = extract<23:16>(v7147)
  t376 = extract<15:8>(v7147)
  t377 = extract<63:56>(v7123)
  t378 = extract<55:48>(v7123)
  t379 = extract<47:40>(v7123)
  t380 = extract<39:32>(v7123)
  t381 = extract<31:24>(v7123)
  t382 = extract<23:16>(v7123)
  t383 = extract<15:8>(v7123)
  t384 = extract<63:56>(v7145)
  t385 = extract<55:48>(v7145)
  t386 = extract<47:40>(v7145)
  t387 = extract<39:32>(v7145)
  t388 = extract<31:24>(v7145)
  t389 = extract<23:16>(v7145)
  t390 = extract<15:8>(v7145)
  t391 = extract<63:56>(v7131)
  t392 = extract<55:48>(v7131)
  t393 = extract<47:40>(v7131)
  t394 = extract<39:32>(v7131)
  t395 = extract<31:24>(v7131)
  t396 = extract<23:16>(v7131)
  t397 = extract<15:8>(v7131)
  t398 = extract<63:56>(v7163)
  t399 = extract<55:48>(v7163)
  t400 = extract<47:40>(v7163)
  t401 = extract<39:32>(v7163)
  t402 = extract<31:24>(v7163)
  t403 = extract<23:16>(v7163)
  t404 = extract<15:8>(v7163)
  t405 = extract<63:56>(v7153)
  t406 = extract<55:48>(v7153)
  t407 = extract<47:40>(v7153)
  t408 = extract<39:32>(v7153)
  t409 = extract<31:24>(v7153)
  t410 = extract<23:16>(v7153)
  t411 = extract<15:8>(v7153)
  t412 = extract<63:56>(v7161)
  t413 = extract<55:48>(v7161)
  t414 = extract<47:40>(v7161)
  t415 = extract<39:32>(v7161)
  t416 = extract<31:24>(v7161)
  t417 = extract<23:16>(v7161)
  t418 = extract<15:8>(v7161)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14118c963: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ba8831: mov rbp, rsp
    rbp = v2770;

    // 0x141ba883b: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x141ba8843: mov r9, r12
    r9 = v2673;

    // 0x141ba8846: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x141ba8889: mov rdx, rax
    rdx = v2842;

    // 0x141ba889c: mov rdx, rcx
    rdx = v2862;

    // 0x141ba88c8: mov r11, r8
    r11 = v2907;

    // 0x141ba88db: sub rdi, rdx
    rdi = v2920;

    // 0x141ba88ef: mov r15, r11
    r15 = v2909;

    // 0x141ba8917: sub rcx, rdx
    rcx = v2862;

    // 0x141ba891a: sub rcx, r8
    rcx = v2985;

    // 0x141ba8921: mov r14, r11
    r14 = v2983;

    // 0x141ba8927: add rbx, rdx
    rbx = v3007;

    // 0x141ba892a: add rbx, r8
    rbx = v3015;

    // 0x141ba892d: add rbx, rcx
    rbx = v3023;

    // 0x141ba896b: add r11, rcx
    r11 = v3041;

    // 0x141ba8982: mov rdx, rax
    rdx = v2842;

    // 0x141ba8988: sub rdx, rcx
    rdx = v3120;

    // 0x141ba89a3: add r11, rcx
    r11 = v3161;

    // 0x141ba89a6: add r11, rdi
    r11 = v3169;

    // 0x141ba89d7: add rdi, rcx
    rdi = v3187;

    // 0x141ba8a02: sub rax, rdx
    rax = v3275;

    // 0x141ba8a19: mov r13, r10
    r13 = v2792;

    // 0x141ba8a23: add rdi, rdx
    rdi = v3305;

    // 0x141ba8a26: add rdi, rcx
    rdi = v3326;

    // 0x141ba8a6e: sub rcx, rdx
    rcx = v3402;

    // 0x141ba8a7e: mov rcx, qword ptr [r9 + 0xc0]
    rcx = v2390;

    // 0x141ba8a8f: add rax, rdx
    rax = v3441;

    // 0x141ba8aa3: add rcx, rdi
    rcx = v3459;

    // 0x141ba8aad: mov rax, qword ptr [r9 + 0xf0]
    rax = v2406;

    // 0x141ba8abe: mov rdi, rax
    rdi = v3490;

    // 0x141ba8ac1: mov r15, rax
    r15 = v3490;

    // 0x141ba8ac4: xor rdi, rdx
    rdi = v3492;

    // 0x141ba8acb: mov rcx, rdi
    rcx = v3505;

    // 0x141ba8ad2: mov r14, rdi
    r14 = v3505;

    // 0x141ba8ae6: mov r10, rax
    r10 = v3490;

    // 0x141ba8ae9: xor r10, r8
    r10 = v3534;

    // 0x141ba8af0: mov rcx, r10
    rcx = v3545;

    // 0x141ba8af7: mov rax, r10
    rax = v3545;

    // 0x141ba8b19: mov r8, r15
    r8 = v3496;

    // 0x141ba8b1c: xor r8, rdi
    r8 = v3596;

    // 0x141ba8b23: mov rcx, r8
    rcx = v3607;

    // 0x141ba8b2a: mov rdx, r8
    rdx = v3607;

    // 0x141ba8b48: mov r8, r15
    r8 = v3496;

    // 0x141ba8b4f: xor r8, rdi
    r8 = v3654;

    // 0x141ba8b56: mov rcx, r8
    rcx = v3676;

    // 0x141ba8b5d: mov r10, r8
    r10 = v3676;

    // 0x141ba8b9f: mov rdx, qword ptr [r9 + 0x50]
    rdx = v2054;

    // 0x141ba8ba3: add rdx, r8
    rdx = t1;

    // 0x141ba8bd6: mov r8, r15
    r8 = v3496;

    // 0x141ba8bd9: xor r8, rdi
    r8 = v3827;

    // 0x141ba8be0: mov rcx, r8
    rcx = v3838;

    // 0x141ba8be7: mov r10, r8
    r10 = v3838;

    // 0x141ba8c12: mov r14, rax
    r14 = v3899;

    // 0x141ba8c19: mov rcx, qword ptr [r9 + 0x88]
    rcx = v2058;

    // 0x141ba8c2a: mov rax, rcx
    rax = v3919;

    // 0x141ba8c2d: mov r15, rcx
    r15 = v3919;

    // 0x141ba8c30: xor rax, rdi
    rax = t2;

    // 0x141ba8c33: imul rax, rdi
    rax = t3;

    // 0x141ba8c37: mov rcx, rax
    rcx = v3934;

    // 0x141ba8c3a: shr rcx, 0x3c
    rcx = t4;

    // 0x141ba8c3e: mov rdx, rax
    rdx = v3934;

    // 0x141ba8c41: shr rdx, 0x20
    rdx = t5;

    // 0x141ba8c45: shr rdx, cl
    rdx = t6;

    // 0x141ba8c48: xor rdx, rax
    rdx = t7;

    // 0x141ba8c55: mov r10, r15
    r10 = v3925;

    // 0x141ba8c58: xor r10, r8
    r10 = t8;

    // 0x141ba8c5b: imul r10, r8
    r10 = t9;

    // 0x141ba8c5f: mov rcx, r10
    rcx = v3981;

    // 0x141ba8c62: shr rcx, 0x3c
    rcx = t10;

    // 0x141ba8c66: mov rax, r10
    rax = v3981;

    // 0x141ba8c69: shr rax, 0x20
    rax = t11;

    // 0x141ba8c6d: shr rax, cl
    rax = t12;

    // 0x141ba8c70: imul rdx, rdi
    rdx = t13;

    // 0x141ba8c74: xor rax, r10
    rax = t14;

    // 0x141ba8c77: imul rax, r8
    rax = t15;

    // 0x141ba8c7b: xor rdx, rax
    rdx = t16;

    // 0x141ba8c88: mov r8, r15
    r8 = v3925;

    // 0x141ba8c8b: xor r8, rdi
    r8 = t17;

    // 0x141ba8c8e: imul r8, rdi
    r8 = t18;

    // 0x141ba8c92: mov rcx, r8
    rcx = v4043;

    // 0x141ba8c95: shr rcx, 0x3c
    rcx = t19;

    // 0x141ba8c99: mov r10, r8
    r10 = v4043;

    // 0x141ba8c9c: shr r10, 0x20
    r10 = t20;

    // 0x141ba8ca0: shr r10, cl
    r10 = t21;

    // 0x141ba8cad: xor rcx, rdx
    rcx = t22;

    // 0x141ba8cb0: xor r10, r8
    r10 = t23;

    // 0x141ba8cb3: imul r10, rdi
    r10 = t24;

    // 0x141ba8cb7: xor r10, rax
    r10 = t25;

    // 0x141ba8cc4: xor rdi, r10
    rdi = t26;

    // 0x141ba8cc7: or rdi, rcx
    rdi = t27;

    // 0x141ba8cd4: mov r8, r15
    r8 = v3925;

    // 0x141ba8cdb: xor r8, rdx
    r8 = t28;

    // 0x141ba8cde: imul r8, rdx
    r8 = t29;

    // 0x141ba8ce2: mov rcx, r8
    rcx = v4137;

    // 0x141ba8ce5: shr rcx, 0x3c
    rcx = t30;

    // 0x141ba8ce9: mov r10, r8
    r10 = v4137;

    // 0x141ba8cec: shr r10, 0x20
    r10 = t31;

    // 0x141ba8cf0: shr r10, cl
    r10 = t32;

    // 0x141ba8cf3: xor r10, r8
    r10 = t33;

    // 0x141ba8cf6: imul r10, rdx
    r10 = t34;

    // 0x141ba8cfa: xor r10, rax
    r10 = t35;

    // 0x141ba8d07: xor rcx, r10
    rcx = t36;

    // 0x141ba8d22: sub rdx, r13
    rdx = v4217;

    // 0x141ba8d29: or rcx, rdi
    rcx = t37;

    // 0x141ba8d33: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x141ba8d3a: mov rcx, qword ptr [r9 + 8]
    rcx = v2048;

    // 0x141ba8d45: mov rcx, qword ptr [r9 + 0x30]
    rcx = v2050;

    // 0x141ba8d5b: mov rcx, qword ptr [r9 + 0xe8]
    rcx = v2051;

    // 0x141ba8d69: mov rcx, qword ptr [r9 + 0x150]
    rcx = v2403;

    // 0x141ba8d74: mov r14, qword ptr [r9 + 0x158]
    r14 = v2059;

    // 0x141ba8d7b: mov rcx, qword ptr [r9 + 0x170]
    rcx = v2049;

    // 0x141ba8db1: sete cl
    rcx = t38;

    // 0x141ba8dba: mov r10, rcx
    r10 = v4369;

    // 0x141ba8dcb: mov rdi, r15
    rdi = v3925;

    // 0x141ba8dce: xor rdi, rsi
    rdi = t39;

    // 0x141ba8dd1: imul rdi, rsi
    rdi = t40;

    // 0x141ba8dd5: mov rcx, rdi
    rcx = v4400;

    // 0x141ba8dd8: shr rcx, 0x3c
    rcx = t41;

    // 0x141ba8ddc: mov r8, rdi
    r8 = v4400;

    // 0x141ba8ddf: shr r8, 0x20
    r8 = t42;

    // 0x141ba8de3: shr r8, cl
    r8 = t43;

    // 0x141ba8de6: xor r8, rdi
    r8 = t44;

    // 0x141ba8de9: imul r8, rsi
    r8 = t45;

    // 0x141ba8ded: xor r8, rax
    r8 = t46;

    // 0x141ba8df7: add rdx, r13
    rdx = v4193;

    // 0x141ba8dfa: mov rax, r8
    rax = v4440;

    // 0x141ba8dfd: sub rax, rdx
    rax = v4466;

    // 0x141ba8e0a: add r11, rax
    r11 = t47;

    // 0x141ba8e17: mov rdi, r9
    rdi = v4359;

    // 0x141ba8e1a: xor rdi, rsi
    rdi = v4486;

    // 0x141ba8e21: mov rcx, rdi
    rcx = v4497;

    // 0x141ba8e28: mov rax, rdi
    rax = v4497;

    // 0x141ba8e36: add r11, rdx
    r11 = v4458;

    // 0x141ba8e4a: mov rsi, r9
    rsi = v4359;

    // 0x141ba8e4d: xor rsi, rdx
    rsi = v4549;

    // 0x141ba8e54: mov rcx, rsi
    rcx = v4560;

    // 0x141ba8e5b: mov rdi, rsi
    rdi = v4560;

    // 0x141ba8e62: shr rdi, cl
    rdi = v4575;

    // 0x141ba8e79: mov rsi, r9
    rsi = v4359;

    // 0x141ba8e7c: xor rsi, rdx
    rsi = v4607;

    // 0x141ba8e83: mov rcx, rsi
    rcx = v4618;

    // 0x141ba8e8a: mov rbx, rsi
    rbx = v4618;

    // 0x141ba8ecb: mov r8, qword ptr [rbp - 0x10]
    r8 = v2950;

    // 0x141ba8edc: sub r13, r11
    r13 = v4718;

    // 0x141ba8f02: mov rdi, r9
    rdi = v4359;

    // 0x141ba8f05: xor rdi, rdx
    rdi = v4754;

    // 0x141ba8f0c: mov rcx, rdi
    rcx = v4776;

    // 0x141ba8f13: mov rbx, rdi
    rbx = v4776;

    // 0x141ba8f3c: mov r8, rdx
    r8 = v4847;

    // 0x141ba8f49: mov rbx, r9
    rbx = v4359;

    // 0x141ba8f4c: xor rbx, rdi
    rbx = v4851;

    // 0x141ba8f53: mov rcx, rbx
    rcx = v4862;

    // 0x141ba8f5a: mov rdx, rbx
    rdx = v4862;

    // 0x141ba8f79: sub rdx, r11
    rdx = v4922;

    // 0x141ba8f7c: sub rdx, r13
    rdx = v4929;

    // 0x141ba8f89: mov rbx, r14
    rbx = v4327;

    // 0x141ba8f8c: xor rbx, rsi
    rbx = t48;

    // 0x141ba8f8f: imul rbx, rsi
    rbx = t49;

    // 0x141ba8f93: mov rcx, rbx
    rcx = v4956;

    // 0x141ba8f96: shr rcx, 0x3c
    rcx = t50;

    // 0x141ba8f9a: mov rax, rbx
    rax = v4956;

    // 0x141ba8f9d: shr rax, 0x20
    rax = t51;

    // 0x141ba8fa1: shr rax, cl
    rax = t52;

    // 0x141ba8fb1: xor rax, rbx
    rax = t53;

    // 0x141ba8fb4: imul rax, rsi
    rax = t54;

    // 0x141ba8fc2: mov rsi, r14
    rsi = v4327;

    // 0x141ba8fc5: xor rsi, rdx
    rsi = t55;

    // 0x141ba8fc8: imul rsi, rdx
    rsi = t56;

    // 0x141ba8fcc: mov rcx, rsi
    rcx = v5017;

    // 0x141ba8fcf: shr rcx, 0x3c
    rcx = t57;

    // 0x141ba8fd3: mov r15, rsi
    r15 = v5017;

    // 0x141ba8fd6: shr r15, 0x20
    r15 = t58;

    // 0x141ba8fda: shr r15, cl
    r15 = t59;

    // 0x141ba8fdd: xor r15, rsi
    r15 = t60;

    // 0x141ba8fe0: imul r15, rdx
    r15 = t61;

    // 0x141ba8fe4: xor r15, rax
    r15 = t62;

    // 0x141ba8ff1: xor rbx, r15
    rbx = t63;

    // 0x141ba8ffe: mov rsi, r14
    rsi = v4327;

    // 0x141ba9001: xor rsi, rdx
    rsi = t64;

    // 0x141ba9004: imul rsi, rdx
    rsi = t65;

    // 0x141ba9008: mov rcx, rsi
    rcx = v5084;

    // 0x141ba900b: shr rcx, 0x3c
    rcx = t66;

    // 0x141ba900f: mov r15, rsi
    r15 = v5084;

    // 0x141ba9012: shr r15, 0x20
    r15 = t67;

    // 0x141ba9016: shr r15, cl
    r15 = t68;

    // 0x141ba9019: xor r15, rsi
    r15 = t69;

    // 0x141ba901c: imul r15, rdx
    r15 = t70;

    // 0x141ba9020: xor r15, rax
    r15 = t71;

    // 0x141ba902d: xor rcx, r15
    rcx = t72;

    // 0x141ba9037: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3005;

    // 0x141ba9042: add rdx, r11
    rdx = v4530;

    // 0x141ba904f: sub rsi, rdx
    rsi = v5165;

    // 0x141ba9061: or rcx, rbx
    rcx = t73;

    // 0x141ba9064: sete r15b
    r15 = t74;

    // 0x141ba9072: mov r9, r14
    r9 = v4327;

    // 0x141ba9075: xor r9, rbx
    r9 = t75;

    // 0x141ba9078: imul r9, rbx
    r9 = t76;

    // 0x141ba907c: mov rcx, r9
    rcx = v5212;

    // 0x141ba907f: shr rcx, 0x3c
    rcx = t77;

    // 0x141ba9083: mov r8, r9
    r8 = v5212;

    // 0x141ba9086: shr r8, 0x20
    r8 = t78;

    // 0x141ba908a: shr r8, cl
    r8 = t79;

    // 0x141ba9090: xor r8, r9
    r8 = t80;

    // 0x141ba9093: imul r8, rbx
    r8 = t81;

    // 0x141ba9097: xor r8, rax
    r8 = t82;

    // 0x141ba90a9: sete dil
    rdi = t83;

    // 0x141ba90b7: xor r14, r8
    r14 = t84;

    // 0x141ba90ba: imul r14, r8
    r14 = t85;

    // 0x141ba90be: mov rcx, r14
    rcx = v5294;

    // 0x141ba90c1: shr rcx, 0x3c
    rcx = t86;

    // 0x141ba90c5: mov r9, r14
    r9 = v5294;

    // 0x141ba90c8: shr r9, 0x20
    r9 = t87;

    // 0x141ba90cc: shr r9, cl
    r9 = t88;

    // 0x141ba90d5: xor r9, r14
    r9 = t89;

    // 0x141ba90d8: imul r9, r8
    r9 = t90;

    // 0x141ba90dc: xor r9, rax
    r9 = t91;

    // 0x141ba90df: sub r9, r11
    r9 = v5343;

    // 0x141ba90e2: sub r9, r13
    r9 = v5350;

    // 0x141ba90e5: sub r9, r10
    r9 = v5358;

    // 0x141ba90e8: sub r9, rsi
    r9 = v5366;

    // 0x141ba90f5: add rax, r9
    rax = t92;

    // 0x141ba90f8: add rdx, qword ptr [rbp - 0x68]
    rdx = v4249;

    // 0x141ba90fc: add rdx, rsi
    rdx = v5392;

    // 0x141ba9110: add rcx, rax
    rcx = v5410;

    // 0x141ba9117: mov rax, rdi
    rax = v5325;

    // 0x141ba911a: mov r15, rdi
    r15 = v5325;

    // 0x141ba9121: or rax, r12
    rax = v5175;

    // 0x141ba9124: or rax, qword ptr [rbp - 0x10]
    rax = v4893;

    // 0x141ba9128: mov rsi, rax
    rsi = v5463;

    // 0x141ba912b: mov r9, qword ptr [rbp - 0x40]
    r9 = v4369;

    // 0x141ba912f: mov rax, r9
    rax = v5472;

    // 0x141ba9132: mov r8, qword ptr [rbp - 0x50]
    r8 = v4199;

    // 0x141ba9136: or rax, r8
    rax = v5476;

    // 0x141ba9139: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4301;

    // 0x141ba9140: mov r11, qword ptr [rbp - 0x90]
    r11 = v4359;

    // 0x141ba9147: sub rdx, r11
    rdx = v5485;

    // 0x141ba915c: mov r14, rsi
    r14 = v5470;

    // 0x141ba915f: or rcx, rsi
    rcx = v5470;

    // 0x141ba9166: mov rdi, rcx
    rdi = v5533;

    // 0x141ba9173: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4262;

    // 0x141ba917a: imul rcx, rdx
    rcx = t93;

    // 0x141ba917e: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4344;

    // 0x141ba9185: sub rdx, r10
    rdx = v5541;

    // 0x141ba9188: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3899;

    // 0x141ba9190: add rdi, r11
    rdi = v5487;

    // 0x141ba919b: sub r11, rdi
    r11 = v5487;

    // 0x141ba91a2: add rsi, r11
    rsi = v5592;

    // 0x141ba91a5: sub rcx, rsi
    rcx = v5543;

    // 0x141ba91a8: sub rcx, r10
    rcx = v5604;

    // 0x141ba91ab: add r11, rdi
    r11 = v5582;

    // 0x141ba91b2: add rsi, rcx
    rsi = v5628;

    // 0x141ba91b5: add r11, rcx
    r11 = v5628;

    // 0x141ba91b8: sub rdx, rsi
    rdx = v5549;

    // 0x141ba91be: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4728;

    // 0x141ba91c6: sub rdx, rsi
    rdx = v5648;

    // 0x141ba91c9: add r11, rsi
    r11 = v5666;

    // 0x141ba91d0: mov r13, r14
    r13 = v5524;

    // 0x141ba91d7: add r11, rdx
    r11 = v5686;

    // 0x141ba9206: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4275;

    // 0x141ba920d: imul rdx, r14
    rdx = t94;

    // 0x141ba9211: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3743;

    // 0x141ba9218: add rdx, r10
    rdx = t95;

    // 0x141ba921b: sub rdx, rcx
    rdx = t96;

    // 0x141ba922c: imul rsi, r14
    rsi = t97;

    // 0x141ba9230: add rsi, r10
    rsi = t98;

    // 0x141ba9233: sub rsi, rcx
    rsi = t99;

    // 0x141ba9236: sub rsi, rdx
    rsi = v5774;

    // 0x141ba923d: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3764;

    // 0x141ba9244: sub r8, rcx
    r8 = t100;

    // 0x141ba9247: sub r8, rdx
    r8 = v5796;

    // 0x141ba924a: sub r8, rsi
    r8 = v5804;

    // 0x141ba924d: add r14, r10
    r14 = t101;

    // 0x141ba9250: sub r14, rcx
    r14 = t102;

    // 0x141ba9253: sub r14, rdx
    r14 = v5828;

    // 0x141ba9256: sub r14, rsi
    r14 = v5836;

    // 0x141ba925c: add rdx, rdi
    rdx = v5852;

    // 0x141ba925f: add rdx, rsi
    rdx = v5860;

    // 0x141ba9266: sub r14, r8
    r14 = v5844;

    // 0x141ba9269: add rdx, r8
    rdx = v5868;

    // 0x141ba9270: add rdx, r14
    rdx = v5888;

    // 0x141ba927d: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4288;

    // 0x141ba9298: sub r10, rsi
    r10 = v5944;

    // 0x141ba929b: add rsi, rdi
    rsi = v5852;

    // 0x141ba929e: mov rcx, r13
    rcx = v5690;

    // 0x141ba92a1: or rcx, rbx
    rcx = v5664;

    // 0x141ba92a8: add rsi, r10
    rsi = v5960;

    // 0x141ba92ba: or rax, r15
    rax = v6002;

    // 0x141ba92c7: imul rdi, rax
    rdi = v6016;

    // 0x141ba92de: mov dil, byte ptr [rbp - 2]
    rdi = t103;

    // 0x141ba92e2: or dil, bl
    rdi = t104;

    // 0x141ba92e5: and dil, r8b
    rdi = t105;

    // 0x141ba92e8: movzx edi, dil
    rdi = t106;

    // 0x141ba92ec: or rdi, rcx
    rdi = v6059;

    // 0x141ba92f9: imul rcx, rdi
    rcx = t107;

    // 0x141ba9307: add rdi, rcx
    rdi = t108;

    // 0x141ba931d: imul rcx, rax
    rcx = v6099;

    // 0x141ba932e: mov r8, qword ptr [rbp - 0x58]
    r8 = v3925;

    // 0x141ba9332: imul r9, r8
    r9 = v6115;

    // 0x141ba933a: imul rax, qword ptr [rbp - 0x60]
    rax = v4314;

    // 0x141ba9343: mov eax, r8d
    rax = t109;

    // 0x141ba9346: and eax, 0x14fdc2
    rax = t110;

    // 0x141ba934b: add eax, eax
    rax = t111;

    // 0x141ba9352: lea edi, [r8 + rcx]
    rdi = t112;

    // 0x141ba935c: and edi, r12d
    rdi = t113;

    // 0x141ba935f: neg eax
    rax = t114;

    // 0x141ba9361: lea r10d, [r8 + rax]
    r10 = t115;

    // 0x141ba9365: add r10d, 0x34fdc2
    r10 = t116;

    // 0x141ba936c: and r10d, r12d
    r10 = t117;

    // 0x141ba936f: mov r15, r8
    r15 = v6115;

    // 0x141ba9372: shr r15, 0x16
    r15 = t118;

    // 0x141ba9376: mov r14, r8
    r14 = v6115;

    // 0x141ba9379: mov r13, r8
    r13 = v6115;

    // 0x141ba937c: shr r14, 0x15
    r14 = t119;

    // 0x141ba9380: and r14d, 0x1e2913
    r14 = t120;

    // 0x141ba938c: setb r8b
    r8 = t121;

    // 0x141ba9396: seta r9b
    r9 = t122;

    // 0x141ba93a4: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3334;

    // 0x141ba93ab: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3471;

    // 0x141ba93b6: add r15d, r8d
    r15 = t123;

    // 0x141ba93be: lea ecx, [r15 + rax]
    rcx = t124;

    // 0x141ba93c2: mov ebx, ecx
    rbx = t124;

    // 0x141ba93c4: and ebx, r12d
    rbx = t125;

    // 0x141ba93c7: sub ecx, r14d
    rcx = t126;

    // 0x141ba93ca: sub ecx, r9d
    rcx = t127;

    // 0x141ba93cd: and r12d, ecx
    r12 = t128;

    // 0x141ba93d0: shl rcx, 0x16
    rcx = t129;

    // 0x141ba93d4: or r10, rcx
    r10 = t130;

    // 0x141ba93d7: mov rdi, r13
    rdi = v6222;

    // 0x141ba93da: shr r13, 0x2c
    r13 = t131;

    // 0x141ba93de: shr rdi, 0x2b
    rdi = t132;

    // 0x141ba93e2: and edi, 0xc542a
    rdi = t133;

    // 0x141ba93ec: setb cl
    rcx = t134;

    // 0x141ba93f8: sete al
    rax = t135;

    // 0x141ba93fb: and eax, r8d
    rax = t136;

    // 0x141ba93fe: or eax, ecx
    rax = t137;

    // 0x141ba9405: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2794;

    // 0x141ba940c: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5422;

    // 0x141ba9423: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6117;

    // 0x141ba942f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5563;

    // 0x141ba943b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6084;

    // 0x141ba9447: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6132;

    // 0x141ba9453: seta cl
    rcx = t138;

    // 0x141ba9456: add r14d, r9d
    r14 = t139;

    // 0x141ba9459: neg r14d
    r14 = t140;

    // 0x141ba9465: sete dl
    rdx = t141;

    // 0x141ba9468: and edx, r9d
    rdx = t142;

    // 0x141ba946b: or edx, ecx
    rdx = t143;

    // 0x141ba946d: or edx, edi
    rdx = t144;

    // 0x141ba946f: add eax, r13d
    rax = t145;

    // 0x141ba9472: sub eax, edx
    rax = t146;

    // 0x141ba947e: and rcx, r10
    rcx = t147;

    // 0x141ba9481: add eax, 0xe2a15
    rax = t148;

    // 0x141ba9486: shl rax, 0x2c
    rax = t149;

    // 0x141ba948a: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4314;

    // 0x141ba948e: sub rcx, rdx
    rcx = t150;

    // 0x141ba9491: add rcx, rax
    rcx = t151;

    // 0x141ba9494: mov r8, qword ptr [rbp - 0x50]
    r8 = v4199;

    // 0x141ba949c: add rcx, rdx
    rcx = v6645;

    // 0x141ba94a9: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4329;

    // 0x141ba94b0: imul rax, rsi
    rax = t152;

    // 0x141ba94b4: sub rax, rcx
    rax = t153;

    // 0x141ba94b7: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4369;

    // 0x141ba94bf: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3925;

    // 0x141ba94c3: sub rdx, rcx
    rdx = t154;

    // 0x141ba94c6: sub rdx, rax
    rdx = v6701;

    // 0x141ba94c9: mov r9, qword ptr [rbp - 0x48]
    r9 = v4728;

    // 0x141ba94d1: sub rsi, rcx
    rsi = t155;

    // 0x141ba94d4: sub rsi, rax
    rsi = v6723;

    // 0x141ba94d7: sub rsi, rdx
    rsi = v6731;

    // 0x141ba94df: add rax, rcx
    rax = v6669;

    // 0x141ba94e2: add rax, rdx
    rax = v6751;

    // 0x141ba94e5: add rax, rsi
    rax = v6759;

    // 0x141ba94f0: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3783;

    // 0x141ba94f7: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4440;

    // 0x141ba94fe: sub rdx, rcx
    rdx = t156;

    // 0x141ba950b: add rax, rdx
    rax = t157;

    // 0x141ba9512: add rax, rcx
    rax = v6786;

    // 0x141ba9533: mov r10, qword ptr [rbp - 0x98]
    r10 = v5175;

    // 0x141ba953e: add rdx, rcx
    rdx = v6840;

    // 0x141ba9553: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3899;

    // 0x141ba9573: add rcx, rdx
    rcx = v6887;

    // 0x141ba957a: sub rdx, rcx
    rdx = v6883;

    // 0x141ba9587: add rsi, rdx
    rsi = v6909;

    // 0x141ba958e: sub rdx, rsi
    rdx = v6901;

    // 0x141ba959b: add rdi, rdx
    rdi = v6931;

    // 0x141ba95a2: sub rdx, rdi
    rdx = v6923;

    // 0x141ba95af: add r8, rdx
    r8 = v6953;

    // 0x141ba95b7: sub rdx, r8
    rdx = v6945;

    // 0x141ba95c4: add r9, rdx
    r9 = v6975;

    // 0x141ba95cb: sub rdx, r9
    rdx = v6967;

    // 0x141ba95d8: add r10, rdx
    r10 = v6997;

    // 0x141ba95e0: add rax, qword ptr [rbp - 0x110]
    rax = v3428;

    // 0x141ba95e7: add rax, rcx
    rax = v7011;

    // 0x141ba95ea: add rax, rsi
    rax = v7019;

    // 0x141ba95ed: add rax, rdi
    rax = v7027;

    // 0x141ba95f0: add rax, r8
    rax = v7035;

    // 0x141ba95f3: add rax, r9
    rax = v7043;

    // 0x141ba95f6: add rax, r10
    rax = v7051;

    // 0x141ba9610: pop rbp
    rbp = v2057;

    // 0x1403df410: mov rsp, r12
    rsp = v6442;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5703;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5900;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5981;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6490;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6503;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6516;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rbx = v6529;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6767;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140146684: mov rsi, r8
    rsi = v7117;

    // 0x140146687: mov rdi, rdx
    rdi = v7167;

    // 0x14014668e: or r9, rcx
    r9 = v7111;

    // 0x14014669b: mov rdx, r9
    rdx = v7304;

    // 0x1401466a2: mov r15, rdx
    r15 = v7315;

    // 0x1401466a9: mov rcx, rdx
    rcx = v7315;

    // 0x1401466b3: xor r15, rdx
    r15 = v7337;

    // 0x1401466ba: xor r15, r9
    r15 = v7351;

    // 0x1401466bd: movzx ebx, word ptr [rdi + 0x3e]
    rbx = 0x0;

    // 0x14014673f: imul ebp, r15d, 0xffffeb8d
    rbp = 0x0;

    // 0x140146779: mov r12, rax
    r12 = v7412;

    // 0x140146783: mov r13, rsi
    r13 = v7293;

    // 0x140146791: lea r14, [rbx + r12]
    r14 = 0x0;

    // 0x1401467ad: xor r9, rcx
    r9 = v7464;

    // 0x1401467b0: xor r9, rax
    r9 = v7466;

    // 0x1401467bd: imul rax, r15
    rax = 0x0;

    // 0x1401467c8: sub r10, rax
    r10 = v7486;

    // 0x1401467cb: mov rcx, rsi
    rcx = v7293;

    // 0x1401467ce: mov rdx, r9
    rdx = v7473;

    // 0x1401467d1: mov r8, r14
    r8 = v7456;

    // 0x1401467d4: call r10
    rsp = 0x7fff001fef88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t158;
    *(uint8_t*)0x7fff001fee4e = t159;
    *(uint8_t*)0x7fff001fee4d = t160;
    *(uint8_t*)0x7fff001fee4c = t161;
    *(uint8_t*)0x7fff001fee4b = t162;
    *(uint8_t*)0x7fff001fee4a = t163;
    *(uint8_t*)0x7fff001fee49 = t164;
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
    *(uint8_t*)0x7fff001fee77 = t165;
    *(uint8_t*)0x7fff001fee76 = t166;
    *(uint8_t*)0x7fff001fee75 = t167;
    *(uint8_t*)0x7fff001fee74 = t168;
    *(uint8_t*)0x7fff001fee73 = t169;
    *(uint8_t*)0x7fff001fee72 = t170;
    *(uint8_t*)0x7fff001fee71 = t171;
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
    *(uint8_t*)0x7fff001fee97 = t172;
    *(uint8_t*)0x7fff001fee96 = t173;
    *(uint8_t*)0x7fff001fee95 = t174;
    *(uint8_t*)0x7fff001fee94 = t175;
    *(uint8_t*)0x7fff001fee93 = t176;
    *(uint8_t*)0x7fff001fee92 = t177;
    *(uint8_t*)0x7fff001fee91 = t178;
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
    *(uint8_t*)0x7fff001feecf = t179;
    *(uint8_t*)0x7fff001feece = t180;
    *(uint8_t*)0x7fff001feecd = t181;
    *(uint8_t*)0x7fff001feecc = t182;
    *(uint8_t*)0x7fff001feecb = t183;
    *(uint8_t*)0x7fff001feeca = t184;
    *(uint8_t*)0x7fff001feec9 = t185;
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
    *(uint8_t*)0x7fff001fee27 = t186;
    *(uint8_t*)0x7fff001fee26 = t187;
    *(uint8_t*)0x7fff001fee25 = t188;
    *(uint8_t*)0x7fff001fee24 = t189;
    *(uint8_t*)0x7fff001fee23 = t190;
    *(uint8_t*)0x7fff001fee22 = t191;
    *(uint8_t*)0x7fff001fee21 = t192;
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
    *(uint8_t*)0x7fff001fef2f = t193;
    *(uint8_t*)0x7fff001fef2e = t194;
    *(uint8_t*)0x7fff001fef2d = t195;
    *(uint8_t*)0x7fff001fef2c = t196;
    *(uint8_t*)0x7fff001fef2b = t197;
    *(uint8_t*)0x7fff001fef2a = t198;
    *(uint8_t*)0x7fff001fef29 = t199;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t200;
    *(uint8_t*)0x7fff001fef3e = t201;
    *(uint8_t*)0x7fff001fef3d = t202;
    *(uint8_t*)0x7fff001fef3c = t203;
    *(uint8_t*)0x7fff001fef3b = t204;
    *(uint8_t*)0x7fff001fef3a = t205;
    *(uint8_t*)0x7fff001fef39 = t206;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t207;
    *(uint8_t*)0x7fff001fef46 = t208;
    *(uint8_t*)0x7fff001fef45 = t209;
    *(uint8_t*)0x7fff001fef44 = t210;
    *(uint8_t*)0x7fff001fef43 = t211;
    *(uint8_t*)0x7fff001fef42 = t212;
    *(uint8_t*)0x7fff001fef41 = t213;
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
    *(uint8_t*)0x7fff001fef67 = t214;
    *(uint8_t*)0x7fff001fef66 = t215;
    *(uint8_t*)0x7fff001fef65 = t216;
    *(uint8_t*)0x7fff001fef64 = t217;
    *(uint8_t*)0x7fff001fef63 = t218;
    *(uint8_t*)0x7fff001fef62 = t219;
    *(uint8_t*)0x7fff001fef61 = t220;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t221;
    *(uint8_t*)0x7fff001fef96 = t222;
    *(uint8_t*)0x7fff001fef95 = t223;
    *(uint8_t*)0x7fff001fef94 = t224;
    *(uint8_t*)0x7fff001fef93 = t225;
    *(uint8_t*)0x7fff001fef92 = t226;
    *(uint8_t*)0x7fff001fef91 = t227;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t228;
    *(uint8_t*)0x7fff001fef9e = t229;
    *(uint8_t*)0x7fff001fef9d = t230;
    *(uint8_t*)0x7fff001fef9c = t231;
    *(uint8_t*)0x7fff001fef9b = t232;
    *(uint8_t*)0x7fff001fef9a = t233;
    *(uint8_t*)0x7fff001fef99 = t234;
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
    *(uint8_t*)0x7fff001fefb7 = t235;
    *(uint8_t*)0x7fff001fefb6 = t236;
    *(uint8_t*)0x7fff001fefb5 = t237;
    *(uint8_t*)0x7fff001fefb4 = t238;
    *(uint8_t*)0x7fff001fefb3 = t239;
    *(uint8_t*)0x7fff001fefb2 = t240;
    *(uint8_t*)0x7fff001fefb1 = t241;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14042a37e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14118c974: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14118c985: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ba8830: push rbp
    *(uint8_t*)0x7fff001fee37 = t214;
    *(uint8_t*)0x7fff001fee36 = t215;
    *(uint8_t*)0x7fff001fee35 = t216;
    *(uint8_t*)0x7fff001fee34 = t217;
    *(uint8_t*)0x7fff001fee33 = t218;
    *(uint8_t*)0x7fff001fee32 = t219;
    *(uint8_t*)0x7fff001fee31 = t220;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ba8865: cmp r12, rax
    *(bytes<0>*)<sym> = 0xdf6dd681f4b84f39;

    // 0x141ba8878: cmp r12, rax
    *(bytes<0>*)<sym> = 0xdf6dd681f4b84f3a;

    // 0x141ba88ad: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x9f7936450308c791;

    // 0x141ba88c1: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x9f7936450308c792;

    // 0x141ba88fc: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x8027ebb7603be91d;

    // 0x141ba8910: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x8027ebb7603be91e;

    // 0x141ba8998: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3005;

    // 0x141ba89fb: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2950;

    // 0x141ba8a1c: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x141ba8a29: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x8a;
    *(uint8_t*)0x7fff001fed2e = 0xce;
    *(uint8_t*)0x7fff001fed2d = 0x77;
    *(uint8_t*)0x7fff001fed2c = 0x17;
    *(uint8_t*)0x7fff001fed2b = 0xc0;
    *(uint8_t*)0x7fff001fed2a = 0xb9;
    *(uint8_t*)0x7fff001fed29 = 0x8a;
    *(uint64_t*)0x7fff001fed28 = v3334;

    // 0x141ba8a85: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v3428;

    // 0x141ba8aa6: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x14;
    *(uint8_t*)0x7fff001fed39 = 0x66;
    *(uint64_t*)0x7fff001fed38 = v3471;

    // 0x141ba8b4b: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3496;

    // 0x141ba8b98: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0xb9;
    *(uint8_t*)0x7fff001fed66 = 0xb1;
    *(uint8_t*)0x7fff001fed65 = 0x86;
    *(uint8_t*)0x7fff001fed64 = 0xef;
    *(uint8_t*)0x7fff001fed63 = 0x5e;
    *(uint8_t*)0x7fff001fed62 = 0xe6;
    *(uint8_t*)0x7fff001fed61 = 0x1d;
    *(uint64_t*)0x7fff001fed60 = v3743;

    // 0x141ba8ba6: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t242;
    *(uint8_t*)0x7fff001fed56 = t243;
    *(uint8_t*)0x7fff001fed55 = t244;
    *(uint8_t*)0x7fff001fed54 = t245;
    *(uint8_t*)0x7fff001fed53 = t246;
    *(uint8_t*)0x7fff001fed52 = t247;
    *(uint8_t*)0x7fff001fed51 = t248;
    *(uint64_t*)0x7fff001fed50 = v3764;

    // 0x141ba8bb0: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x44;
    *(uint8_t*)0x7fff001fed36 = 0x3;
    *(uint8_t*)0x7fff001fed35 = 0x7b;
    *(uint8_t*)0x7fff001fed34 = 0xea;
    *(uint8_t*)0x7fff001fed33 = 0x65;
    *(uint8_t*)0x7fff001fed32 = 0xe3;
    *(uint8_t*)0x7fff001fed31 = 0xfc;
    *(uint64_t*)0x7fff001fed30 = v3783;

    // 0x141ba8c05: cmp r10, rax
    *(bytes<0>*)<sym> = 0x39d08281f371e0ca;

    // 0x141ba8c15: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3899;

    // 0x141ba8cd7: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t249;
    *(uint8_t*)0x7fff001fedde = t250;
    *(uint8_t*)0x7fff001feddd = t251;
    *(uint8_t*)0x7fff001feddc = t252;
    *(uint8_t*)0x7fff001feddb = t253;
    *(uint8_t*)0x7fff001fedda = t254;
    *(uint8_t*)0x7fff001fedd9 = t255;
    *(uint64_t*)0x7fff001fedd8 = v3925;

    // 0x141ba8d14: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4199;

    // 0x141ba8d2c: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2794;

    // 0x141ba8d36: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x56;
    *(uint8_t*)0x7fff001fedce = 0x43;
    *(uint8_t*)0x7fff001fedcd = 0xa3;
    *(uint8_t*)0x7fff001fedcc = 0x4e;
    *(uint8_t*)0x7fff001fedcb = 0xc8;
    *(uint8_t*)0x7fff001fedca = 0x94;
    *(uint8_t*)0x7fff001fedc9 = 0x84;
    *(uint64_t*)0x7fff001fedc8 = v4249;

    // 0x141ba8d3e: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t256;
    *(uint8_t*)0x7fff001fed86 = t257;
    *(uint8_t*)0x7fff001fed85 = t258;
    *(uint8_t*)0x7fff001fed84 = t259;
    *(uint8_t*)0x7fff001fed83 = t260;
    *(uint8_t*)0x7fff001fed82 = t261;
    *(uint8_t*)0x7fff001fed81 = t262;
    *(uint64_t*)0x7fff001fed80 = v4262;

    // 0x141ba8d49: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t263;
    *(uint8_t*)0x7fff001fed7e = t264;
    *(uint8_t*)0x7fff001fed7d = t265;
    *(uint8_t*)0x7fff001fed7c = t266;
    *(uint8_t*)0x7fff001fed7b = t267;
    *(uint8_t*)0x7fff001fed7a = t268;
    *(uint8_t*)0x7fff001fed79 = t269;
    *(uint64_t*)0x7fff001fed78 = v4275;

    // 0x141ba8d54: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v4288;

    // 0x141ba8d62: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t270;
    *(uint8_t*)0x7fff001fed96 = t271;
    *(uint8_t*)0x7fff001fed95 = t272;
    *(uint8_t*)0x7fff001fed94 = t273;
    *(uint8_t*)0x7fff001fed93 = t274;
    *(uint8_t*)0x7fff001fed92 = t275;
    *(uint8_t*)0x7fff001fed91 = t276;
    *(uint64_t*)0x7fff001fed90 = v4301;

    // 0x141ba8d70: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t277;
    *(uint8_t*)0x7fff001fedd6 = t278;
    *(uint8_t*)0x7fff001fedd5 = t279;
    *(uint8_t*)0x7fff001fedd4 = t280;
    *(uint8_t*)0x7fff001fedd3 = t281;
    *(uint8_t*)0x7fff001fedd2 = t282;
    *(uint8_t*)0x7fff001fedd1 = t283;
    *(uint64_t*)0x7fff001fedd0 = v4314;

    // 0x141ba8d82: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t284;
    *(uint8_t*)0x7fff001fed46 = t285;
    *(uint8_t*)0x7fff001fed45 = t286;
    *(uint8_t*)0x7fff001fed44 = t287;
    *(uint8_t*)0x7fff001fed43 = t288;
    *(uint8_t*)0x7fff001fed42 = t289;
    *(uint8_t*)0x7fff001fed41 = t290;
    *(uint64_t*)0x7fff001fed40 = v4329;

    // 0x141ba8d97: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4344;

    // 0x141ba8db4: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t291;
    *(uint8_t*)0x7fff001fee2e = t291;

    // 0x141ba8dbd: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4369;

    // 0x141ba8df0: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t292;
    *(uint8_t*)0x7fff001fed4e = t293;
    *(uint8_t*)0x7fff001fed4d = t294;
    *(uint8_t*)0x7fff001fed4c = t295;
    *(uint8_t*)0x7fff001fed4b = t296;
    *(uint8_t*)0x7fff001fed4a = t297;
    *(uint8_t*)0x7fff001fed49 = t298;
    *(uint64_t*)0x7fff001fed48 = v4440;

    // 0x141ba8ebe: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x88;

    // 0x141ba8ec4: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x5a;
    *(uint8_t*)0x7fff001fedae = 0x79;
    *(uint8_t*)0x7fff001fedad = 0x6a;
    *(uint8_t*)0x7fff001fedac = 0xb;
    *(uint8_t*)0x7fff001fedab = 0x1e;
    *(uint8_t*)0x7fff001fedaa = 0xea;
    *(uint8_t*)0x7fff001feda9 = 0x43;
    *(uint64_t*)0x7fff001feda8 = v2796;

    // 0x141ba8ee2: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4728;

    // 0x141ba8efb: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4359;

    // 0x141ba8f36: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xb28b0b0c4c6b1626;

    // 0x141ba8f6b: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4893;

    // 0x141ba905a: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5175;

    // 0x141ba90a6: cmp r8, rcx
    *(bytes<0>*)<sym> = t299;

    // 0x141ba9113: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xd9;
    *(uint8_t*)0x7fff001fee1e = 0x72;
    *(uint8_t*)0x7fff001fee1d = 0xf0;
    *(uint8_t*)0x7fff001fee1c = 0x89;
    *(uint8_t*)0x7fff001fee1b = 0xda;
    *(uint8_t*)0x7fff001fee1a = 0x54;
    *(uint8_t*)0x7fff001fee19 = 0xb6;
    *(uint64_t*)0x7fff001fee18 = v5422;

    // 0x141ba911d: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5325;

    // 0x141ba9193: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5563;

    // 0x141ba91d3: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5524;

    // 0x141ba92e8: movzx edi, dil
    *(bytes<0>*)<sym> = t300;
    *(bytes<0>*)<sym> = t301;

    // 0x141ba930f: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6084;

    // 0x141ba9336: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t302;
    *(uint8_t*)0x7fff001fee16 = t303;
    *(uint8_t*)0x7fff001fee15 = t304;
    *(uint8_t*)0x7fff001fee14 = t305;
    *(uint8_t*)0x7fff001fee13 = t306;
    *(uint8_t*)0x7fff001fee12 = t307;
    *(uint8_t*)0x7fff001fee11 = t308;
    *(uint64_t*)0x7fff001fee10 = v6117;

    // 0x141ba933f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t309;
    *(uint8_t*)0x7fff001fee06 = t310;
    *(uint8_t*)0x7fff001fee05 = t311;
    *(uint8_t*)0x7fff001fee04 = t312;
    *(uint8_t*)0x7fff001fee03 = t313;
    *(uint8_t*)0x7fff001fee02 = t314;
    *(uint8_t*)0x7fff001fee01 = t315;
    *(uint64_t*)0x7fff001fee00 = v6132;

    // 0x141ba9343: mov eax, r8d
    *(bytes<0>*)<sym> = t316;

    // 0x141ba9346: and eax, 0x14fdc2
    *(bytes<0>*)<sym> = t317;

    // 0x141ba934b: add eax, eax
    *(bytes<0>*)<sym> = t318;

    // 0x141ba9352: lea edi, [r8 + rcx]
    *(bytes<0>*)<sym> = t319;

    // 0x141ba935c: and edi, r12d
    *(bytes<0>*)<sym> = t320;

    // 0x141ba935f: neg eax
    *(bytes<0>*)<sym> = t321;

    // 0x141ba9361: lea r10d, [r8 + rax]
    *(bytes<0>*)<sym> = t322;

    // 0x141ba9365: add r10d, 0x34fdc2
    *(bytes<0>*)<sym> = t323;

    // 0x141ba936c: and r10d, r12d
    *(bytes<0>*)<sym> = t324;

    // 0x141ba9380: and r14d, 0x1e2913
    *(bytes<0>*)<sym> = t325;

    // 0x141ba938a: cmp edi, ecx
    *(bytes<0>*)<sym> = t326;

    // 0x141ba9393: cmp r10d, edi
    *(bytes<0>*)<sym> = t327;

    // 0x141ba93b2: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0x66;
    *(uint64_t*)0x7fff001ff008 = v6277;

    // 0x141ba93b6: add r15d, r8d
    *(bytes<0>*)<sym> = t328;

    // 0x141ba93be: lea ecx, [r15 + rax]
    *(bytes<0>*)<sym> = t329;

    // 0x141ba93c4: and ebx, r12d
    *(bytes<0>*)<sym> = t330;

    // 0x141ba93c7: sub ecx, r14d
    *(bytes<0>*)<sym> = t331;

    // 0x141ba93ca: sub ecx, r9d
    *(bytes<0>*)<sym> = t332;

    // 0x141ba93cd: and r12d, ecx
    *(bytes<0>*)<sym> = t333;

    // 0x141ba93e2: and edi, 0xc542a
    *(bytes<0>*)<sym> = t334;

    // 0x141ba93ea: cmp ebx, eax
    *(bytes<0>*)<sym> = t335;

    // 0x141ba93f1: test r15d, 0x3fffff
    *(bytes<0>*)<sym> = t336;

    // 0x141ba93fb: and eax, r8d
    *(bytes<0>*)<sym> = t337;

    // 0x141ba93fe: or eax, ecx
    *(bytes<0>*)<sym> = t338;

    // 0x141ba9402: cmp r12d, ebx
    *(bytes<0>*)<sym> = t339;

    // 0x141ba9410: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = 0xd9;
    *(uint8_t*)0x7fff001fee46 = 0x72;
    *(uint8_t*)0x7fff001fee45 = 0xf0;
    *(uint8_t*)0x7fff001fee44 = 0x89;
    *(uint8_t*)0x7fff001fee43 = 0xda;
    *(uint8_t*)0x7fff001fee42 = 0x54;
    *(uint8_t*)0x7fff001fee41 = 0xb6;
    *(uint64_t*)0x7fff001fee40 = v6444;

    // 0x141ba9414: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v5703;

    // 0x141ba9419: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xf0;
    *(uint64_t*)0x7fff001fee70 = v5900;

    // 0x141ba941e: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x7f;
    *(uint8_t*)0x7fff001fee8c = 0xff;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x1f;
    *(uint8_t*)0x7fff001fee89 = 0xf0;
    *(uint64_t*)0x7fff001fee88 = v5981;

    // 0x141ba9427: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t340;
    *(uint8_t*)0x7fff001feece = t341;
    *(uint8_t*)0x7fff001feecd = t342;
    *(uint8_t*)0x7fff001feecc = t343;
    *(uint8_t*)0x7fff001feecb = t344;
    *(uint8_t*)0x7fff001feeca = t345;
    *(uint8_t*)0x7fff001feec9 = t346;
    *(uint64_t*)0x7fff001feec8 = v6490;

    // 0x141ba9433: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v6503;

    // 0x141ba943f: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6516;

    // 0x141ba944b: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t347;
    *(uint8_t*)0x7fff001fef96 = t348;
    *(uint8_t*)0x7fff001fef95 = t349;
    *(uint8_t*)0x7fff001fef94 = t350;
    *(uint8_t*)0x7fff001fef93 = t351;
    *(uint8_t*)0x7fff001fef92 = t352;
    *(uint8_t*)0x7fff001fef91 = t353;
    *(uint64_t*)0x7fff001fef90 = v6529;

    // 0x141ba9456: add r14d, r9d
    *(bytes<0>*)<sym> = t354;

    // 0x141ba9459: neg r14d
    *(bytes<0>*)<sym> = t355;

    // 0x141ba945e: test r14d, 0x3fffff
    *(bytes<0>*)<sym> = t356;

    // 0x141ba9468: and edx, r9d
    *(bytes<0>*)<sym> = t357;

    // 0x141ba946b: or edx, ecx
    *(bytes<0>*)<sym> = t358;

    // 0x141ba946d: or edx, edi
    *(bytes<0>*)<sym> = t359;

    // 0x141ba946f: add eax, r13d
    *(bytes<0>*)<sym> = t360;

    // 0x141ba9472: sub eax, edx
    *(bytes<0>*)<sym> = t361;

    // 0x141ba9481: add eax, 0xe2a15
    *(bytes<0>*)<sym> = t362;

    // 0x141ba94e8: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t363;
    *(uint8_t*)0x7fff001fefb6 = t364;
    *(uint8_t*)0x7fff001fefb5 = t365;
    *(uint8_t*)0x7fff001fefb4 = t366;
    *(uint8_t*)0x7fff001fefb3 = t367;
    *(uint8_t*)0x7fff001fefb2 = t368;
    *(uint8_t*)0x7fff001fefb1 = t369;
    *(uint64_t*)0x7fff001fefb0 = v6767;

    // 0x141ba9541: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6854;

    // 0x1403df413: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xf4;
    *(uint64_t*)0x7fff001fee38 = 0x1403df418;

    // 0x1403df420: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xf4;
    *(uint64_t*)0x7fff001feff8 = 0x1403df424;

    // 0x140146674: push r15
    *(uint8_t*)0x7fff001feff7 = t370;
    *(uint8_t*)0x7fff001feff6 = t371;
    *(uint8_t*)0x7fff001feff5 = t372;
    *(uint8_t*)0x7fff001feff4 = t373;
    *(uint8_t*)0x7fff001feff3 = t374;
    *(uint8_t*)0x7fff001feff2 = t375;
    *(uint8_t*)0x7fff001feff1 = t376;
    *(uint64_t*)0x7fff001feff0 = v7147;

    // 0x140146676: push r14
    *(uint8_t*)0x7fff001fefef = t377;
    *(uint8_t*)0x7fff001fefee = t378;
    *(uint8_t*)0x7fff001fefed = t379;
    *(uint8_t*)0x7fff001fefec = t380;
    *(uint8_t*)0x7fff001fefeb = t381;
    *(uint8_t*)0x7fff001fefea = t382;
    *(uint8_t*)0x7fff001fefe9 = t383;
    *(uint64_t*)0x7fff001fefe8 = v7123;

    // 0x140146678: push r13
    *(uint8_t*)0x7fff001fefe7 = t384;
    *(uint8_t*)0x7fff001fefe6 = t385;
    *(uint8_t*)0x7fff001fefe5 = t386;
    *(uint8_t*)0x7fff001fefe4 = t387;
    *(uint8_t*)0x7fff001fefe3 = t388;
    *(uint8_t*)0x7fff001fefe2 = t389;
    *(uint8_t*)0x7fff001fefe1 = t390;
    *(uint64_t*)0x7fff001fefe0 = v7145;

    // 0x14014667a: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x7f;
    *(uint8_t*)0x7fff001fefdc = 0xff;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x1f;
    *(uint8_t*)0x7fff001fefd9 = 0xf0;
    *(uint64_t*)0x7fff001fefd8 = v7121;

    // 0x14014667c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t391;
    *(uint8_t*)0x7fff001fefd6 = t392;
    *(uint8_t*)0x7fff001fefd5 = t393;
    *(uint8_t*)0x7fff001fefd4 = t394;
    *(uint8_t*)0x7fff001fefd3 = t395;
    *(uint8_t*)0x7fff001fefd2 = t396;
    *(uint8_t*)0x7fff001fefd1 = t397;
    *(uint64_t*)0x7fff001fefd0 = v7131;

    // 0x14014667d: push rdi
    *(uint8_t*)0x7fff001fefcf = t398;
    *(uint8_t*)0x7fff001fefce = t399;
    *(uint8_t*)0x7fff001fefcd = t400;
    *(uint8_t*)0x7fff001fefcc = t401;
    *(uint8_t*)0x7fff001fefcb = t402;
    *(uint8_t*)0x7fff001fefca = t403;
    *(uint8_t*)0x7fff001fefc9 = t404;
    *(uint64_t*)0x7fff001fefc8 = v7163;

    // 0x14014667e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t405;
    *(uint8_t*)0x7fff001fefc6 = t406;
    *(uint8_t*)0x7fff001fefc5 = t407;
    *(uint8_t*)0x7fff001fefc4 = t408;
    *(uint8_t*)0x7fff001fefc3 = t409;
    *(uint8_t*)0x7fff001fefc2 = t410;
    *(uint8_t*)0x7fff001fefc1 = t411;
    *(uint64_t*)0x7fff001fefc0 = v7153;

    // 0x14014667f: push rbx
    *(uint8_t*)0x7fff001fefbf = t412;
    *(uint8_t*)0x7fff001fefbe = t413;
    *(uint8_t*)0x7fff001fefbd = t414;
    *(uint8_t*)0x7fff001fefbc = t415;
    *(uint8_t*)0x7fff001fefbb = t416;
    *(uint8_t*)0x7fff001fefba = t417;
    *(uint8_t*)0x7fff001fefb9 = t418;
    *(uint64_t*)0x7fff001fefb8 = v7161;

    // 0x1401466cf: cmp eax, 0x9f12
    *(bytes<0>*)<sym> = 0xffff60ee;

    // 0x14014674d: cmp eax, 0xe37d
    *(bytes<0>*)<sym> = 0xffff1c83;

    // 0x140146760: cmp eax, 0xfffe
    *(bytes<0>*)<sym> = 0xffff0002;

    // 0x140146767: cmp eax, 0xffff
    *(bytes<0>*)<sym> = 0xffff0001;

    // 0x140146786: cmp eax, 0xe37d
    *(bytes<0>*)<sym> = 0xffff1c83;

    // 0x1401467d4: call r10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x14;
    *(uint8_t*)0x7fff001fef89 = 0x67;
    *(uint64_t*)0x7fff001fef88 = 0x1401467d7;

    // 0xacb141101a6bd174: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
