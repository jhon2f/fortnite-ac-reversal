# Devirtualized pseudocode — chain driver_1403bd82a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bd82a` |
| seed | `0x3966fc095df89d39` |
| insns_emulated | `4000` |
| expected_insns | `817` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1862` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 767 |
| raw mem_writes | 7385 |
| stmts after lifting | 8152 |
| constant-only writes before fold | 7328 |
| constant-only writes after fold  | 7328 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 6722 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1864
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v3320 - v3286)
    t3 = (v3322 + v3313)
    t4 = (v3338 + v3330)
    t5 = (v3933 ^ v3931)
    t6 = (v3935 * v3931)
    t7 = (v3946 >> 0x3c)
    t8 = (v3955 >> 0x20)
    t9 = (v3957 >> (zext<64>(extract<7:0>(v3948)) & 0x3f))
   t10 = (v3984 ^ v3971)
   t11 = (v3986 * v3971)
   t12 = (v3997 >> 0x3c)
   t13 = (v4006 >> 0x20)
   t14 = (v4008 >> (zext<64>(extract<7:0>(v3999)) & 0x3f))
   t15 = (v3964 ^ v3942)
   t16 = (v4022 * v3931)
   t17 = (v4015 ^ v3993)
   t18 = (v4033 * v3971)
   t19 = (v4029 ^ v4040)
   t20 = (v4051 ^ v4044)
   t21 = (v4075 ^ v4073)
   t22 = (v4077 * v4073)
   t23 = (v4088 >> 0x3c)
   t24 = (v4097 >> 0x20)
   t25 = (v4099 >> (zext<64>(extract<7:0>(v4090)) & 0x3f))
   t26 = (v4106 ^ v4084)
   t27 = (v4113 * v4073)
   t28 = (v4120 ^ v4040)
   t29 = (v4131 ^ v4124)
   t30 = (v4155 ^ v4153)
   t31 = (v4170 * v4153)
   t32 = (v4181 >> 0x3c)
   t33 = (v4190 >> 0x20)
   t34 = (v4192 >> (zext<64>(extract<7:0>(v4183)) & 0x3f))
   t35 = (v4199 ^ v4177)
   t36 = (v4206 * v4153)
   t37 = (v4213 ^ v4040)
   t38 = (v4224 ^ v4217)
   t39 = (v4301 | v4060)
   t40 = (v4303 | v4233)
   t41 = concat(0x0, ((v4315 == 1) ? 0x1 : 0x0))
   t42 = (v4343 ^ v4341)
   t43 = (v4345 * v4341)
   t44 = (v4356 >> 0x3c)
   t45 = (v4365 >> 0x20)
   t46 = (v4367 >> (zext<64>(extract<7:0>(v4358)) & 0x3f))
   t47 = (v4374 ^ v4352)
   t48 = (v4381 * v4341)
   t49 = (v4388 ^ v4040)
   t50 = (v4415 + v4407)
   t51 = (v4897 ^ v4893)
   t52 = (v4899 * v4893)
   t53 = (v4910 >> 0x3c)
   t54 = (v4919 >> 0x20)
   t55 = (v4921 >> (zext<64>(extract<7:0>(v4912)) & 0x3f))
   t56 = (v4928 ^ v4906)
   t57 = (v4945 * v4893)
   t58 = (v4958 ^ v4956)
   t59 = (v4960 * v4956)
   t60 = (v4971 >> 0x3c)
   t61 = (v4980 >> 0x20)
   t62 = (v4982 >> (zext<64>(extract<7:0>(v4973)) & 0x3f))
   t63 = (v4989 ^ v4967)
   t64 = (v4996 * v4956)
   t65 = (v4952 ^ v5003)
   t66 = (v5016 ^ v5014)
   t67 = (v5018 * v5014)
   t68 = (v5029 >> 0x3c)
   t69 = (v5038 >> 0x20)
   t70 = (v5040 >> (zext<64>(extract<7:0>(v5031)) & 0x3f))
   t71 = (v5054 ^ v5007)
   t72 = (v5047 ^ v5025)
   t73 = (v5063 * v5014)
   t74 = (v5070 ^ v5003)
   t75 = (v5081 ^ v5074)
   t76 = (v5083 | v5056)
   t77 = concat(0x332239da1b758d, ((v5147 == 1) ? 0x1 : 0x0))
   t78 = (v5170 ^ v5168)
   t79 = (v5172 * v5168)
   t80 = (v5183 >> 0x3c)
   t81 = (v5192 >> 0x20)
   t82 = (v5194 >> (zext<64>(extract<7:0>(v5185)) & 0x3f))
   t83 = (v5201 ^ v5179)
   t84 = (v5232 * v5168)
   t85 = (v5239 ^ v5003)
   t86 = concat(0x0, ((v5258 == 1) ? 0x1 : 0x0))
   t87 = (v5279 ^ v5275)
   t88 = (v5281 * v5275)
   t89 = (v5292 >> 0x3c)
   t90 = (v5301 >> 0x20)
   t91 = (v5303 >> (zext<64>(extract<7:0>(v5294)) & 0x3f))
   t92 = (v5310 ^ v5288)
   t93 = (v5317 * v5275)
   t94 = (v5324 ^ v5003)
   t95 = (v5367 + v5359)
   t96 = (v5433 - v5435)
   t97 = -(v5435)
   t98 = (v5620 - v5277)
   t99 = (v5712 + v5277)
  t100 = (v5805 | v4133)
  t101 = (v5435 - v5814)
  t102 = (v5807 | v4053)
  t103 = concat(extract<63:8>(v5833), ((v5838 == 0) ? 0x1 : 0x0))
  t104 = concat(extract<63:8>(v5833), (((v5838 == 0) ? 0x1 : 0x0) | 0x1))
  t105 = concat(extract<63:8>(v5833), ((((v5838 == 0) ? 0x1 : 0x0) | 0x1) & 0xcb))
  t106 = zext<?>(v5864)
  t107 = (v5874 * v5816)
  t108 = (v5881 + v5814)
  t109 = zext<?>(v5897)
  t110 = zext<?>(v5905)
  t111 = zext<?>(v5929)
  t112 = (v5962 >> 0x19)
  t113 = zext<?>(v5973)
  t114 = zext<?>(v5976)
  t115 = concat(0x0, (((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0))
  t116 = concat(0x0, (((~(v6010) & ~(v6014)) == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v6018)
  t118 = zext<?>(v6029)
  t119 = zext<?>(v6037)
  t120 = zext<?>(v6046)
  t121 = zext<?>(v6055)
  t122 = (v6047 << 0x19)
  t123 = (v6077 >> 0x32)
  t124 = zext<?>(v6095)
  t125 = concat(0x0, (((~(v6112) & ~(v6116)) == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v6120)
  t127 = concat(0x0, ((v6141 == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v6145)
  t129 = zext<?>(v6153)
  t130 = concat(0x0, (((~(v6170) & ~(v6174)) == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v6243)
  t132 = zext<?>(v6252)
  t133 = concat(0x0, ((v6273 == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v6277)
  t135 = zext<?>(v6285)
  t136 = zext<?>(v6293)
  t137 = zext<?>(v6302)
  t138 = zext<?>(v6311)
  t139 = zext<?>(v6320)
  t140 = (v6329 & v6070)
  t141 = (v6321 << 0x32)
  t142 = (v6331 | v6338)
  t143 = (v6352 - v6345)
  t144 = (v6364 + v6345)
  t145 = (v6387 - v6345)
  t146 = (v6397 + v6345)
  t147 = (v6522 - v6520)
  t148 = extract<63:56>(v2048)
  t149 = extract<55:48>(v2048)
  t150 = extract<47:40>(v2048)
  t151 = extract<39:32>(v2048)
  t152 = extract<31:24>(v2048)
  t153 = extract<23:16>(v2048)
  t154 = extract<15:8>(v2048)
  t155 = extract<63:56>(v2050)
  t156 = extract<55:48>(v2050)
  t157 = extract<47:40>(v2050)
  t158 = extract<39:32>(v2050)
  t159 = extract<31:24>(v2050)
  t160 = extract<23:16>(v2050)
  t161 = extract<15:8>(v2050)
  t162 = extract<63:56>(v2054)
  t163 = extract<55:48>(v2054)
  t164 = extract<47:40>(v2054)
  t165 = extract<39:32>(v2054)
  t166 = extract<31:24>(v2054)
  t167 = extract<23:16>(v2054)
  t168 = extract<15:8>(v2054)
  t169 = extract<63:56>(v2058)
  t170 = extract<55:48>(v2058)
  t171 = extract<47:40>(v2058)
  t172 = extract<39:32>(v2058)
  t173 = extract<31:24>(v2058)
  t174 = extract<23:16>(v2058)
  t175 = extract<15:8>(v2058)
  t176 = extract<63:56>(v2056)
  t177 = extract<55:48>(v2056)
  t178 = extract<47:40>(v2056)
  t179 = extract<39:32>(v2056)
  t180 = extract<31:24>(v2056)
  t181 = extract<23:16>(v2056)
  t182 = extract<15:8>(v2056)
  t183 = extract<63:56>(v2051)
  t184 = extract<55:48>(v2051)
  t185 = extract<47:40>(v2051)
  t186 = extract<39:32>(v2051)
  t187 = extract<31:24>(v2051)
  t188 = extract<23:16>(v2051)
  t189 = extract<15:8>(v2051)
  t190 = extract<63:56>(v2053)
  t191 = extract<55:48>(v2053)
  t192 = extract<47:40>(v2053)
  t193 = extract<39:32>(v2053)
  t194 = extract<31:24>(v2053)
  t195 = extract<23:16>(v2053)
  t196 = extract<15:8>(v2053)
  t197 = extract<63:56>(v2055)
  t198 = extract<55:48>(v2055)
  t199 = extract<47:40>(v2055)
  t200 = extract<39:32>(v2055)
  t201 = extract<31:24>(v2055)
  t202 = extract<23:16>(v2055)
  t203 = extract<15:8>(v2055)
  t204 = extract<63:56>(v2057)
  t205 = extract<55:48>(v2057)
  t206 = extract<47:40>(v2057)
  t207 = extract<39:32>(v2057)
  t208 = extract<31:24>(v2057)
  t209 = extract<23:16>(v2057)
  t210 = extract<15:8>(v2057)
  t211 = extract<63:56>(v2403)
  t212 = extract<55:48>(v2403)
  t213 = extract<47:40>(v2403)
  t214 = extract<39:32>(v2403)
  t215 = extract<31:24>(v2403)
  t216 = extract<23:16>(v2403)
  t217 = extract<15:8>(v2403)
  t218 = extract<63:56>(v2059)
  t219 = extract<55:48>(v2059)
  t220 = extract<47:40>(v2059)
  t221 = extract<39:32>(v2059)
  t222 = extract<31:24>(v2059)
  t223 = extract<23:16>(v2059)
  t224 = extract<15:8>(v2059)
  t225 = extract<63:56>(v2049)
  t226 = extract<55:48>(v2049)
  t227 = extract<47:40>(v2049)
  t228 = extract<39:32>(v2049)
  t229 = extract<31:24>(v2049)
  t230 = extract<23:16>(v2049)
  t231 = extract<15:8>(v2049)
  t232 = extract<63:56>(v3352)
  t233 = extract<55:48>(v3352)
  t234 = extract<47:40>(v3352)
  t235 = extract<39:32>(v3352)
  t236 = extract<31:24>(v3352)
  t237 = extract<23:16>(v3352)
  t238 = extract<15:8>(v3352)
  t239 = extract<63:56>(v3747)
  t240 = extract<55:48>(v3747)
  t241 = extract<47:40>(v3747)
  t242 = extract<39:32>(v3747)
  t243 = extract<31:24>(v3747)
  t244 = extract<23:16>(v3747)
  t245 = extract<15:8>(v3747)
  t246 = extract<63:56>(v3760)
  t247 = extract<55:48>(v3760)
  t248 = extract<47:40>(v3760)
  t249 = extract<39:32>(v3760)
  t250 = extract<31:24>(v3760)
  t251 = extract<23:16>(v3760)
  t252 = extract<15:8>(v3760)
  t253 = extract<63:56>(v3788)
  t254 = extract<55:48>(v3788)
  t255 = extract<47:40>(v3788)
  t256 = extract<39:32>(v3788)
  t257 = extract<31:24>(v3788)
  t258 = extract<23:16>(v3788)
  t259 = extract<15:8>(v3788)
  t260 = extract<63:56>(v3801)
  t261 = extract<55:48>(v3801)
  t262 = extract<47:40>(v3801)
  t263 = extract<39:32>(v3801)
  t264 = extract<31:24>(v3801)
  t265 = extract<23:16>(v3801)
  t266 = extract<15:8>(v3801)
  t267 = extract<63:56>(v3814)
  t268 = extract<55:48>(v3814)
  t269 = extract<47:40>(v3814)
  t270 = extract<39:32>(v3814)
  t271 = extract<31:24>(v3814)
  t272 = extract<23:16>(v3814)
  t273 = extract<15:8>(v3814)
  t274 = extract<63:56>(v3827)
  t275 = extract<55:48>(v3827)
  t276 = extract<47:40>(v3827)
  t277 = extract<39:32>(v3827)
  t278 = extract<31:24>(v3827)
  t279 = extract<23:16>(v3827)
  t280 = extract<15:8>(v3827)
  t281 = extract<63:56>(v3840)
  t282 = extract<55:48>(v3840)
  t283 = extract<47:40>(v3840)
  t284 = extract<39:32>(v3840)
  t285 = extract<31:24>(v3840)
  t286 = extract<23:16>(v3840)
  t287 = extract<15:8>(v3840)
  t288 = extract<63:56>(v3853)
  t289 = extract<55:48>(v3853)
  t290 = extract<47:40>(v3853)
  t291 = extract<39:32>(v3853)
  t292 = extract<31:24>(v3853)
  t293 = extract<23:16>(v3853)
  t294 = extract<15:8>(v3853)
  t295 = extract<63:56>(v3866)
  t296 = extract<55:48>(v3866)
  t297 = extract<47:40>(v3866)
  t298 = extract<39:32>(v3866)
  t299 = extract<31:24>(v3866)
  t300 = extract<23:16>(v3866)
  t301 = extract<15:8>(v3866)
  t302 = extract<63:56>(v4053)
  t303 = extract<55:48>(v4053)
  t304 = extract<47:40>(v4053)
  t305 = extract<39:32>(v4053)
  t306 = extract<31:24>(v4053)
  t307 = extract<23:16>(v4053)
  t308 = extract<15:8>(v4053)
  t309 = extract<63:56>(v4133)
  t310 = extract<55:48>(v4133)
  t311 = extract<47:40>(v4133)
  t312 = extract<39:32>(v4133)
  t313 = extract<31:24>(v4133)
  t314 = extract<23:16>(v4133)
  t315 = extract<15:8>(v4133)
  t316 = extract<63:56>(v3786)
  t317 = extract<55:48>(v3786)
  t318 = extract<47:40>(v3786)
  t319 = extract<39:32>(v3786)
  t320 = extract<31:24>(v3786)
  t321 = extract<23:16>(v3786)
  t322 = extract<15:8>(v3786)
  t323 = extract<63:56>(v4226)
  t324 = extract<55:48>(v4226)
  t325 = extract<47:40>(v4226)
  t326 = extract<39:32>(v4226)
  t327 = extract<31:24>(v4226)
  t328 = extract<23:16>(v4226)
  t329 = extract<15:8>(v4226)
  t330 = extract<63:56>(v5212)
  t331 = extract<55:48>(v5212)
  t332 = extract<47:40>(v5212)
  t333 = extract<39:32>(v5212)
  t334 = extract<31:24>(v5212)
  t335 = extract<23:16>(v5212)
  t336 = extract<15:8>(v5212)
  t337 = (v5243 - v5250)
  t338 = extract<63:56>(v5601)
  t339 = extract<55:48>(v5601)
  t340 = extract<47:40>(v5601)
  t341 = extract<39:32>(v5601)
  t342 = extract<31:24>(v5601)
  t343 = extract<23:16>(v5601)
  t344 = extract<15:8>(v5601)
  t345 = extract<63:56>(v5716)
  t346 = extract<55:48>(v5716)
  t347 = extract<47:40>(v5716)
  t348 = extract<39:32>(v5716)
  t349 = extract<31:24>(v5716)
  t350 = extract<23:16>(v5716)
  t351 = extract<15:8>(v5716)
  t352 = ((((v5838 == 0) ? 0x1 : 0x0) | 0x1) & 0xcb)
  t353 = zext<?>(v5863)
  t354 = extract<31:0>(v5895)
  t355 = (v5905 & 0x1ffffff)
  t356 = extract<31:0>(v5966)
  t357 = -(v5929)
  t358 = (v5973 + extract<31:0>(v5999))
  t359 = (v6018 & 0x1ffffff)
  t360 = (v6018 - v5976)
  t361 = (v6037 - extract<31:0>(v6016))
  t362 = (0x1ffffff & v6046)
  t363 = extract<31:0>(v6079)
  t364 = -(v6029)
  t365 = (extract<31:0>(v5966) + extract<31:0>(v5999))
  t366 = (v6120 & 0x1ffffff)
  t367 = (extract<31:0>(v6143) & extract<31:0>(v5999))
  t368 = (v6145 | extract<31:0>(v6118))
  t369 = (v6055 - v6029)
  t370 = extract<63:56>(v6191)
  t371 = extract<55:48>(v6191)
  t372 = extract<47:40>(v6191)
  t373 = extract<39:32>(v6191)
  t374 = extract<31:24>(v6191)
  t375 = extract<23:16>(v6191)
  t376 = extract<15:8>(v6191)
  t377 = extract<63:56>(v6204)
  t378 = extract<55:48>(v6204)
  t379 = extract<47:40>(v6204)
  t380 = extract<39:32>(v6204)
  t381 = extract<31:24>(v6204)
  t382 = extract<23:16>(v6204)
  t383 = extract<15:8>(v6204)
  t384 = extract<63:56>(v5885)
  t385 = extract<55:48>(v5885)
  t386 = extract<47:40>(v5885)
  t387 = extract<39:32>(v5885)
  t388 = extract<31:24>(v5885)
  t389 = extract<23:16>(v5885)
  t390 = extract<15:8>(v5885)
  t391 = (v5976 + extract<31:0>(v6016))
  t392 = -(v6243)
  t393 = (v6252 & 0x1ffffff)
  t394 = (extract<31:0>(v6275) & extract<31:0>(v6016))
  t395 = (v6277 | extract<31:0>(v6241))
  t396 = (v6285 + v6095)
  t397 = (v6302 + v6153)
  t398 = (v6311 - v6293)
  t399 = extract<63:56>(v6368)
  t400 = extract<55:48>(v6368)
  t401 = extract<47:40>(v6368)
  t402 = extract<39:32>(v6368)
  t403 = extract<31:24>(v6368)
  t404 = extract<23:16>(v6368)
  t405 = extract<15:8>(v6368)
  t406 = extract<63:56>(v6401)
  t407 = extract<55:48>(v6401)
  t408 = extract<47:40>(v6401)
  t409 = extract<39:32>(v6401)
  t410 = extract<31:24>(v6401)
  t411 = extract<23:16>(v6401)
  t412 = extract<15:8>(v6401)
  t413 = extract<63:56>(v6536)
  t414 = extract<55:48>(v6536)
  t415 = extract<47:40>(v6536)
  t416 = extract<39:32>(v6536)
  t417 = extract<31:24>(v6536)
  t418 = extract<23:16>(v6536)
  t419 = extract<15:8>(v6536)
  t420 = extract<63:56>(v6571)
  t421 = extract<55:48>(v6571)
  t422 = extract<47:40>(v6571)
  t423 = extract<39:32>(v6571)
  t424 = extract<31:24>(v6571)
  t425 = extract<23:16>(v6571)
  t426 = extract<15:8>(v6571)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410c3658: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14095fcaa: mov rbp, rsp
    rbp = v2783;

    // 0x14095fcb4: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x14095fcbc: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x14095fcdb: mov rax, rcx
    rax = v2826;

    // 0x14095fd01: mov r8, rsi
    r8 = v2865;

    // 0x14095fd18: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14095fd2d: setb bl
    rbx = t1;

    // 0x14095fd33: or bl, r8b
    rbx = t1;

    // 0x14095fd36: mov r15, r8
    r15 = v2867;

    // 0x14095fd3c: imul rsi, rdi
    rsi = v2840;

    // 0x14095fd7f: mov r9, rcx
    r9 = v2987;

    // 0x14095fd9f: mov r10, r14
    r10 = v2805;

    // 0x14095fdaf: mov r9, rdi
    r9 = v3007;

    // 0x14095fdbd: sub r10, r9
    r10 = v3070;

    // 0x14095fdcd: sub rdi, r9
    rdi = v3007;

    // 0x14095fdd3: add r8, r9
    r8 = v3104;

    // 0x14095fdda: sub rdi, rbx
    rdi = v3096;

    // 0x14095fddd: add r8, rbx
    r8 = v3112;

    // 0x14095fde8: add r8, rdi
    r8 = v3132;

    // 0x14095fe0c: mov rcx, r9
    rcx = v3193;

    // 0x14095fe23: sub r10, rcx
    r10 = v3216;

    // 0x14095fe36: sub r9, rcx
    r9 = v3193;

    // 0x14095fe39: add rdi, rcx
    rdi = v3242;

    // 0x14095fe40: sub r9, rbx
    r9 = v3250;

    // 0x14095fe43: add rdi, rbx
    rdi = v3258;

    // 0x14095fe46: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14095fe52: add rdi, r9
    rdi = v3278;

    // 0x14095fe66: mov r9, r14
    r9 = v2805;

    // 0x14095fe69: sub r9, rax
    r9 = t2;

    // 0x14095fe6c: add r9, rcx
    r9 = t3;

    // 0x14095fe79: add rcx, r9
    rcx = t4;

    // 0x14095fe80: add rcx, rax
    rcx = v3286;

    // 0x14095fe87: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14095fe99: mov r10, rax
    r10 = v3371;

    // 0x14095fe9c: mov r15, rax
    r15 = v3371;

    // 0x14095fe9f: xor r10, r9
    r10 = v3373;

    // 0x14095fea6: mov rcx, r10
    rcx = v3386;

    // 0x14095fead: mov rax, r10
    rax = v3386;

    // 0x14095fec1: mov r14, r15
    r14 = v3377;

    // 0x14095fec4: xor r14, rbx
    r14 = v3415;

    // 0x14095fecb: mov rcx, r14
    rcx = v3426;

    // 0x14095fed2: mov rdi, r14
    rdi = v3426;

    // 0x14095fef4: mov rbx, r15
    rbx = v3377;

    // 0x14095fef7: xor rbx, r10
    rbx = v3477;

    // 0x14095fefe: mov rcx, rbx
    rcx = v3488;

    // 0x14095ff05: mov r9, rbx
    r9 = v3488;

    // 0x14095ff23: mov rbx, r15
    rbx = v3377;

    // 0x14095ff2d: xor rbx, r10
    rbx = v3535;

    // 0x14095ff34: mov rcx, rbx
    rcx = v3557;

    // 0x14095ff3b: mov r14, rbx
    r14 = v3557;

    // 0x14095ff94: mov rbx, r15
    rbx = v3377;

    // 0x14095ff97: xor rbx, r9
    rbx = v3666;

    // 0x14095ff9e: mov rcx, rbx
    rcx = v3677;

    // 0x14095ffa5: mov r15, rbx
    r15 = v3677;

    // 0x14095ffc6: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14095ffd1: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14095ffda: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14095ffef: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x14095fff4: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140960000: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14096000f: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14096001e: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x14096002d: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14096003c: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14096004b: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14096005a: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x140960086: mov rdi, rax
    rdi = v3911;

    // 0x14096009a: mov r10, rdx
    r10 = v3786;

    // 0x14096009d: xor r10, r9
    r10 = t5;

    // 0x1409600a0: imul r10, r9
    r10 = t6;

    // 0x1409600a4: mov rcx, r10
    rcx = v3942;

    // 0x1409600a7: shr rcx, 0x3c
    rcx = t7;

    // 0x1409600ab: mov rsi, r10
    rsi = v3942;

    // 0x1409600ae: shr rsi, 0x20
    rsi = t8;

    // 0x1409600b2: shr rsi, cl
    rsi = t9;

    // 0x1409600c6: mov r12, rdx
    r12 = v3786;

    // 0x1409600c9: xor r12, r15
    r12 = t10;

    // 0x1409600cc: imul r12, r15
    r12 = t11;

    // 0x1409600d0: mov rcx, r12
    rcx = v3993;

    // 0x1409600d3: shr rcx, 0x3c
    rcx = t12;

    // 0x1409600d7: mov rax, r12
    rax = v3993;

    // 0x1409600da: shr rax, 0x20
    rax = t13;

    // 0x1409600de: shr rax, cl
    rax = t14;

    // 0x1409600e1: xor rsi, r10
    rsi = t15;

    // 0x1409600e4: imul rsi, r9
    rsi = t16;

    // 0x1409600e8: xor rax, r12
    rax = t17;

    // 0x1409600eb: imul rax, r15
    rax = t18;

    // 0x1409600ef: xor rsi, rax
    rsi = t19;

    // 0x1409600fc: xor rcx, rsi
    rcx = t20;

    // 0x1409600ff: mov rbx, rcx
    rbx = v4053;

    // 0x140960113: mov r9, rdx
    r9 = v3786;

    // 0x140960116: xor r9, rsi
    r9 = t21;

    // 0x140960119: imul r9, rsi
    r9 = t22;

    // 0x14096011d: mov rcx, r9
    rcx = v4084;

    // 0x140960120: shr rcx, 0x3c
    rcx = t23;

    // 0x140960124: mov r10, r9
    r10 = v4084;

    // 0x140960127: shr r10, 0x20
    r10 = t24;

    // 0x14096012b: shr r10, cl
    r10 = t25;

    // 0x14096012e: xor r10, r9
    r10 = t26;

    // 0x140960131: imul r10, rsi
    r10 = t27;

    // 0x140960135: xor r10, rax
    r10 = t28;

    // 0x140960142: xor rcx, r10
    rcx = t29;

    // 0x140960145: mov r15, rcx
    r15 = v4133;

    // 0x140960159: mov r9, rdx
    r9 = v3786;

    // 0x14096015c: mov r12, rdx
    r12 = v3786;

    // 0x140960166: xor r9, rsi
    r9 = t30;

    // 0x140960169: imul r9, rsi
    r9 = t31;

    // 0x14096016d: mov rcx, r9
    rcx = v4177;

    // 0x140960170: shr rcx, 0x3c
    rcx = t32;

    // 0x140960174: mov r10, r9
    r10 = v4177;

    // 0x140960177: shr r10, 0x20
    r10 = t33;

    // 0x14096017b: shr r10, cl
    r10 = t34;

    // 0x14096017e: xor r10, r9
    r10 = t35;

    // 0x140960181: imul r10, rsi
    r10 = t36;

    // 0x140960185: xor r10, rax
    r10 = t37;

    // 0x140960192: xor rcx, r10
    rcx = t38;

    // 0x140960195: mov r9, rcx
    r9 = v4226;

    // 0x1409601a3: mov r8, r13
    r8 = v2807;

    // 0x1409601b2: mov rdx, qword ptr [rbp - 8]
    rdx = v2985;

    // 0x1409601c9: sub rsi, r14
    rsi = v4287;

    // 0x1409601d0: mov rcx, r15
    rcx = v4140;

    // 0x1409601d3: or rcx, rbx
    rcx = t39;

    // 0x1409601d6: or rcx, r9
    rcx = t40;

    // 0x1409601de: sete cl
    rcx = t41;

    // 0x1409601e3: mov rdi, rcx
    rdi = v4321;

    // 0x1409601f4: mov r9, r12
    r9 = v4157;

    // 0x1409601f7: xor r9, rdx
    r9 = t42;

    // 0x1409601fa: imul r9, rdx
    r9 = t43;

    // 0x1409601fe: mov rcx, r9
    rcx = v4352;

    // 0x140960201: shr rcx, 0x3c
    rcx = t44;

    // 0x140960205: mov r10, r9
    r10 = v4352;

    // 0x140960208: shr r10, 0x20
    r10 = t45;

    // 0x14096020c: shr r10, cl
    r10 = t46;

    // 0x14096020f: xor r10, r9
    r10 = t47;

    // 0x140960212: imul r10, rdx
    r10 = t48;

    // 0x140960216: xor r10, rax
    r10 = t49;

    // 0x140960219: add rsi, r14
    rsi = v4246;

    // 0x14096021c: sub r10, rsi
    r10 = v4392;

    // 0x140960229: add rax, r10
    rax = t50;

    // 0x140960230: add rax, rsi
    rax = v4399;

    // 0x140960233: mov rbx, rax
    rbx = v4429;

    // 0x140960240: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3894;

    // 0x140960244: mov rsi, rdi
    rsi = v4441;

    // 0x140960247: xor rsi, rdx
    rsi = v4439;

    // 0x14096024e: mov rcx, rsi
    rcx = v4452;

    // 0x140960255: mov rax, rsi
    rax = v4452;

    // 0x140960269: mov r14, rdi
    r14 = v4441;

    // 0x14096026c: xor r14, r10
    r14 = v4481;

    // 0x140960273: mov rcx, r14
    rcx = v4492;

    // 0x14096027a: mov r15, r14
    r15 = v4492;

    // 0x1409602ac: mov r9, rdi
    r9 = v4441;

    // 0x1409602af: mov r10, rdi
    r10 = v4441;

    // 0x1409602b2: xor r10, rsi
    r10 = v4559;

    // 0x1409602b9: mov rcx, r10
    rcx = v4572;

    // 0x1409602c0: mov r15, r10
    r15 = v4572;

    // 0x1409602f5: sub r15, rbx
    r15 = v4648;

    // 0x1409602f8: mov rdi, rbx
    rdi = v4437;

    // 0x14096031d: mov r10, r9
    r10 = v4561;

    // 0x140960320: xor r10, rsi
    r10 = v4697;

    // 0x140960327: mov rcx, r10
    rcx = v4708;

    // 0x14096032e: mov r12, r10
    r12 = v4708;

    // 0x140960367: mov r14, rsi
    r14 = v4788;

    // 0x140960378: mov r10, r9
    r10 = v4561;

    // 0x14096037b: xor r10, rdx
    r10 = v4808;

    // 0x140960382: mov rcx, r10
    rcx = v4819;

    // 0x140960389: mov rsi, r10
    rsi = v4819;

    // 0x14096039d: sub rsi, rbx
    rsi = v4859;

    // 0x1409603a4: sub rsi, r15
    rsi = v4866;

    // 0x1409603b1: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3853;

    // 0x1409603b8: mov r10, rbx
    r10 = v4895;

    // 0x1409603bb: xor r10, rax
    r10 = t51;

    // 0x1409603be: imul r10, rax
    r10 = t52;

    // 0x1409603c2: mov rcx, r10
    rcx = v4906;

    // 0x1409603c5: shr rcx, 0x3c
    rcx = t53;

    // 0x1409603c9: mov rdx, r10
    rdx = v4906;

    // 0x1409603cc: shr rdx, 0x20
    rdx = t54;

    // 0x1409603d0: shr rdx, cl
    rdx = t55;

    // 0x1409603e0: xor rdx, r10
    rdx = t56;

    // 0x1409603e3: imul rdx, rax
    rdx = t57;

    // 0x1409603f1: mov r10, rbx
    r10 = v4895;

    // 0x1409603f4: xor r10, rax
    r10 = t58;

    // 0x1409603f7: imul r10, rax
    r10 = t59;

    // 0x1409603fb: mov rcx, r10
    rcx = v4967;

    // 0x1409603fe: shr rcx, 0x3c
    rcx = t60;

    // 0x140960402: mov rsi, r10
    rsi = v4967;

    // 0x140960405: shr rsi, 0x20
    rsi = t61;

    // 0x140960409: shr rsi, cl
    rsi = t62;

    // 0x14096040c: xor rsi, r10
    rsi = t63;

    // 0x14096040f: imul rsi, rax
    rsi = t64;

    // 0x140960413: xor rdx, rsi
    rdx = t65;

    // 0x140960420: mov r10, rbx
    r10 = v4895;

    // 0x140960423: xor r10, rax
    r10 = t66;

    // 0x140960426: imul r10, rax
    r10 = t67;

    // 0x14096042a: mov rcx, r10
    rcx = v5025;

    // 0x14096042d: shr rcx, 0x3c
    rcx = t68;

    // 0x140960431: mov r12, r10
    r12 = v5025;

    // 0x140960434: shr r12, 0x20
    r12 = t69;

    // 0x140960438: shr r12, cl
    r12 = t70;

    // 0x140960445: xor rcx, rdx
    rcx = t71;

    // 0x140960448: xor r12, r10
    r12 = t72;

    // 0x14096044b: imul r12, rax
    r12 = t73;

    // 0x14096044f: xor r12, rsi
    r12 = t74;

    // 0x14096045c: xor r13, r12
    r13 = t75;

    // 0x140960466: mov r9, qword ptr [rbp - 0x30]
    r9 = v2913;

    // 0x140960471: add rdx, rdi
    rdx = v4658;

    // 0x14096047e: sub rdi, rdx
    rdi = v5115;

    // 0x14096048d: or r13, rcx
    r13 = t76;

    // 0x14096049a: mov rax, qword ptr [rbp - 0x20]
    rax = v3155;

    // 0x1409604a6: sete r8b
    r8 = t77;

    // 0x1409604b4: mov rax, rbx
    rax = v4895;

    // 0x1409604b7: xor rax, r12
    rax = t78;

    // 0x1409604ba: imul rax, r12
    rax = t79;

    // 0x1409604be: mov rcx, rax
    rcx = v5179;

    // 0x1409604c1: shr rcx, 0x3c
    rcx = t80;

    // 0x1409604c5: mov r13, rax
    r13 = v5179;

    // 0x1409604c8: shr r13, 0x20
    r13 = t81;

    // 0x1409604cc: shr r13, cl
    r13 = t82;

    // 0x1409604d9: mov r14, qword ptr [rbp - 0x40]
    r14 = v3292;

    // 0x1409604dd: mov r10, qword ptr [rbp - 0x38]
    r10 = v3352;

    // 0x1409604e8: xor r13, rax
    r13 = t83;

    // 0x1409604eb: imul r13, r12
    r13 = t84;

    // 0x1409604ef: xor r13, rsi
    r13 = t85;

    // 0x140960504: sete cl
    rcx = t86;

    // 0x14096050d: mov r14, rcx
    r14 = v5266;

    // 0x14096051a: mov r13, rbx
    r13 = v4895;

    // 0x14096051d: mov r8, rbx
    r8 = v4895;

    // 0x140960520: xor r8, rax
    r8 = t87;

    // 0x140960523: imul r8, rax
    r8 = t88;

    // 0x140960527: mov rcx, r8
    rcx = v5288;

    // 0x14096052a: shr rcx, 0x3c
    rcx = t89;

    // 0x14096052e: mov r12, r8
    r12 = v5288;

    // 0x140960531: shr r12, 0x20
    r12 = t90;

    // 0x140960535: shr r12, cl
    r12 = t91;

    // 0x140960538: xor r12, r8
    r12 = t92;

    // 0x14096053b: imul r12, rax
    r12 = t93;

    // 0x14096053f: xor r12, rsi
    r12 = t94;

    // 0x140960542: sub r12, qword ptr [rbp - 0x18]
    r12 = v5328;

    // 0x140960546: sub r12, r15
    r12 = v5335;

    // 0x140960549: sub r12, r11
    r12 = v5343;

    // 0x14096054c: sub r12, rdi
    r12 = v5351;

    // 0x140960559: add rax, r12
    rax = t95;

    // 0x14096055c: add rdx, qword ptr [rbp - 0x98]
    rdx = v3734;

    // 0x140960563: add rdx, rdi
    rdx = v5377;

    // 0x140960577: add rcx, rax
    rcx = v5395;

    // 0x14096057e: or r14, qword ptr [rbp - 0x10]
    r14 = v5125;

    // 0x140960582: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3747;

    // 0x140960586: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3786;

    // 0x14096058d: sub rdx, r11
    rdx = t96;

    // 0x140960590: mov r8, qword ptr [rbp - 8]
    r8 = v4321;

    // 0x140960594: mov rsi, r8
    rsi = v5445;

    // 0x140960597: or rsi, qword ptr [rbp - 0x88]
    rsi = v4269;

    // 0x1409605a2: or rsi, qword ptr [rbp - 0x90]
    rsi = v3911;

    // 0x1409605ad: mov rax, qword ptr [rbp - 0x78]
    rax = v2807;

    // 0x1409605b9: mov r15, qword ptr [rbp - 0x60]
    r15 = v3894;

    // 0x1409605bd: mov rax, r15
    rax = v5504;

    // 0x1409605c3: mov rcx, rsi
    rcx = v5467;

    // 0x1409605ca: sub rax, r11
    rax = t97;

    // 0x1409605cd: sub rax, rcx
    rax = v5521;

    // 0x1409605d0: sub rdx, rcx
    rdx = v5437;

    // 0x1409605d3: add rcx, r11
    rcx = v5435;

    // 0x1409605d6: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4788;

    // 0x1409605da: mov rsi, rbx
    rsi = v5553;

    // 0x1409605dd: mov r9, qword ptr [rbp - 0x70]
    r9 = v4660;

    // 0x1409605e1: or rsi, r9
    rsi = v5557;

    // 0x1409605ec: add rcx, rax
    rcx = v5545;

    // 0x1409605ef: sub rdx, rax
    rdx = v5537;

    // 0x1409605f6: add rdx, rcx
    rdx = v5581;

    // 0x1409605fd: mov r10, qword ptr [rbp - 0x58]
    r10 = v3760;

    // 0x140960601: sub r10, r13
    r10 = t98;

    // 0x140960616: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4764;

    // 0x140960633: mov rdx, rcx
    rdx = v5677;

    // 0x140960636: or rdx, r14
    rdx = v5690;

    // 0x14096063d: mov rcx, r10
    rcx = v5622;

    // 0x140960640: imul rcx, rdx
    rcx = v5710;

    // 0x140960644: add rcx, r13
    rcx = t99;

    // 0x14096064b: mov rdx, qword ptr [rbp - 0x120]
    rdx = v2955;

    // 0x140960652: or rax, rdx
    rax = v5735;

    // 0x140960655: or rax, r9
    rax = v5737;

    // 0x140960658: or rax, r8
    rax = v5744;

    // 0x14096065b: or rax, r14
    rax = v5751;

    // 0x14096065e: mov r10, r14
    r10 = v5426;

    // 0x140960665: or rax, rbx
    rax = v5758;

    // 0x140960672: imul rcx, rax
    rcx = v5785;

    // 0x140960683: imul r12, qword ptr [rbp - 0xd8]
    r12 = v3773;

    // 0x14096068b: mov rax, qword ptr [rbp - 0xc0]
    rax = v4226;

    // 0x140960692: or rax, qword ptr [rbp - 0xc8]
    rax = t100;

    // 0x140960699: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3814;

    // 0x1409606a0: sub r11, rdi
    r11 = t101;

    // 0x1409606a3: mov rcx, rdx
    rcx = v5735;

    // 0x1409606a9: or rax, qword ptr [rbp - 0xd0]
    rax = t102;

    // 0x1409606b0: setne al
    rax = t103;

    // 0x1409606b3: or al, cl
    rax = t104;

    // 0x1409606b5: and al, sil
    rax = t105;

    // 0x1409606b8: or r10, r9
    r10 = v5557;

    // 0x1409606bb: movzx eax, al
    rax = t106;

    // 0x1409606be: or r10, rax
    r10 = v5865;

    // 0x1409606c1: or r10, rbx
    r10 = v5867;

    // 0x1409606c4: imul r10, r11
    r10 = t107;

    // 0x1409606c8: add r10, rdi
    r10 = t108;

    // 0x1409606ce: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3788;

    // 0x1409606d2: or eax, ecx
    rax = t109;

    // 0x1409606d4: lea edi, [r15 + rcx]
    rdi = t110;

    // 0x1409606d8: mov edx, edi
    rdx = t110;

    // 0x1409606e7: and edx, ebx
    rdx = t111;

    // 0x1409606eb: mov rsi, r15
    rsi = v5504;

    // 0x1409606f8: mov rax, rcx
    rax = v5895;

    // 0x1409606fb: mov r13, rcx
    r13 = v5895;

    // 0x1409606fe: shr rax, 0x19
    rax = t112;

    // 0x140960702: lea r9d, [rsi + rax]
    r9 = t113;

    // 0x140960706: or esi, eax
    rsi = t114;

    // 0x14096070d: seta cl
    rcx = t115;

    // 0x140960715: seta r14b
    r14 = t116;

    // 0x140960719: add r9d, ecx
    r9 = t117;

    // 0x14096071c: mov edx, r9d
    rdx = t117;

    // 0x14096071f: and edx, ebx
    rdx = t118;

    // 0x140960721: sub r9d, esi
    r9 = t119;

    // 0x140960724: sub r9d, r14d
    r9 = t120;

    // 0x140960727: and ebx, r9d
    rbx = t121;

    // 0x14096072a: shl r9, 0x19
    r9 = t122;

    // 0x14096072e: or rdi, r9
    rdi = v6063;

    // 0x140960731: mov r8, r13
    r8 = v5964;

    // 0x140960734: shr r8, 0x32
    r8 = t123;

    // 0x14096073f: or r9d, r8d
    r9 = t124;

    // 0x140960748: seta r13b
    r13 = t125;

    // 0x14096074c: add eax, ecx
    rax = t126;

    // 0x140960756: sete r11b
    r11 = t127;

    // 0x14096075a: and r11d, ecx
    r11 = t128;

    // 0x14096075d: or r11d, r13d
    r11 = t129;

    // 0x140960764: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2673;

    // 0x14096076b: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5407;

    // 0x140960772: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5601;

    // 0x14096077a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5716;

    // 0x14096078a: mov r12, rcx
    r12 = v6176;

    // 0x14096078d: seta al
    rax = t130;

    // 0x140960790: add esi, r14d
    rsi = t131;

    // 0x140960793: neg esi
    rsi = t132;

    // 0x14096079d: sete cl
    rcx = t133;

    // 0x1409607a0: and ecx, r14d
    rcx = t134;

    // 0x1409607a3: or ecx, eax
    rcx = t135;

    // 0x1409607a5: add ecx, r9d
    rcx = t136;

    // 0x1409607a8: add r15d, r8d
    r15 = t137;

    // 0x1409607ab: add r15d, r11d
    r15 = t138;

    // 0x1409607ae: sub r15d, ecx
    r15 = t139;

    // 0x1409607bb: and rax, rdi
    rax = t140;

    // 0x1409607be: shl r15, 0x32
    r15 = t141;

    // 0x1409607c2: or rax, r15
    rax = t142;

    // 0x1409607c5: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3788;

    // 0x1409607c9: sub rcx, rax
    rcx = t143;

    // 0x1409607cc: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5692;

    // 0x1409607d0: imul rcx, rsi
    rcx = v6354;

    // 0x1409607d4: add rcx, rax
    rcx = t144;

    // 0x1409607df: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3801;

    // 0x1409607e6: sub rcx, rax
    rcx = t145;

    // 0x1409607e9: imul rcx, rsi
    rcx = v6389;

    // 0x1409607ed: add rcx, rax
    rcx = t146;

    // 0x140960806: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3377;

    // 0x14096080d: sub rax, rdx
    rax = v6422;

    // 0x140960830: sub rax, rcx
    rax = v6455;

    // 0x140960838: add rax, rcx
    rax = v6449;

    // 0x14096083b: add rdx, rax
    rdx = v6471;

    // 0x140960841: mov r10, qword ptr [rbp - 0x10]
    r10 = v5426;

    // 0x140960849: add rax, rdx
    rax = v6479;

    // 0x140960854: mov rax, qword ptr [rbp - 0x100]
    rax = v3827;

    // 0x14096085b: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3879;

    // 0x140960862: sub rcx, rax
    rcx = t147;

    // 0x140960869: add rcx, rax
    rcx = v6520;

    // 0x14096087e: imul rax, rsi
    rax = v6555;

    // 0x14096088f: imul rcx, qword ptr [rbp - 0x110]
    rcx = v3840;

    // 0x14096089f: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5467;

    // 0x1409608a6: mov rax, qword ptr [rbp - 0x118]
    rax = v3866;

    // 0x1409608ad: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5153;

    // 0x1409608b1: sub rax, rcx
    rax = v6595;

    // 0x1409608b4: or rdx, r10
    rdx = v6495;

    // 0x1409608bb: add rdx, rcx
    rdx = v6597;

    // 0x1409608d0: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3622;

    // 0x1409608e1: mov rdx, rcx
    rdx = v6649;

    // 0x1409608f1: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4269;

    // 0x1409608fc: add rcx, rax
    rcx = v6661;

    // 0x140960911: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3911;

    // 0x140960934: add rcx, rdx
    rcx = v6708;

    // 0x14096093b: sub rdx, rcx
    rdx = v6704;

    // 0x14096093e: mov rsi, qword ptr [rbp - 8]
    rsi = v4321;

    // 0x140960946: sub rdx, rsi
    rdx = v6722;

    // 0x140960949: mov r9, rsi
    r9 = v6732;

    // 0x140960956: add rsi, rdx
    rsi = v6746;

    // 0x14096095e: sub rdx, rsi
    rdx = v6736;

    // 0x14096096b: add rdi, rdx
    rdi = v6768;

    // 0x140960973: sub rdx, rdi
    rdx = v6760;

    // 0x140960980: add r8, rdx
    r8 = v6790;

    // 0x140960987: add rax, qword ptr [rbp - 0x130]
    rax = v2805;

    // 0x14096098e: add rax, rcx
    rax = v6804;

    // 0x140960991: add rax, r9
    rax = v6812;

    // 0x140960994: add rax, rsi
    rax = v6820;

    // 0x140960997: add rax, rdi
    rax = v6828;

    // 0x14096099a: add rax, r8
    rax = v6836;

    // 0x1409609b4: pop rbp
    rbp = v2057;

    // 0x140432977: mov rsp, r12
    rsp = v6239;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6191;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6204;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5801;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5885;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6368;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6401;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6501;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6536;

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
    rbx = v6571;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6618;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140432987: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t148;
    *(uint8_t*)0x7fff001fee4e = t149;
    *(uint8_t*)0x7fff001fee4d = t150;
    *(uint8_t*)0x7fff001fee4c = t151;
    *(uint8_t*)0x7fff001fee4b = t152;
    *(uint8_t*)0x7fff001fee4a = t153;
    *(uint8_t*)0x7fff001fee49 = t154;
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
    *(uint8_t*)0x7fff001fee77 = t155;
    *(uint8_t*)0x7fff001fee76 = t156;
    *(uint8_t*)0x7fff001fee75 = t157;
    *(uint8_t*)0x7fff001fee74 = t158;
    *(uint8_t*)0x7fff001fee73 = t159;
    *(uint8_t*)0x7fff001fee72 = t160;
    *(uint8_t*)0x7fff001fee71 = t161;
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
    *(uint8_t*)0x7fff001fee97 = t162;
    *(uint8_t*)0x7fff001fee96 = t163;
    *(uint8_t*)0x7fff001fee95 = t164;
    *(uint8_t*)0x7fff001fee94 = t165;
    *(uint8_t*)0x7fff001fee93 = t166;
    *(uint8_t*)0x7fff001fee92 = t167;
    *(uint8_t*)0x7fff001fee91 = t168;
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
    *(uint8_t*)0x7fff001feecf = t169;
    *(uint8_t*)0x7fff001feece = t170;
    *(uint8_t*)0x7fff001feecd = t171;
    *(uint8_t*)0x7fff001feecc = t172;
    *(uint8_t*)0x7fff001feecb = t173;
    *(uint8_t*)0x7fff001feeca = t174;
    *(uint8_t*)0x7fff001feec9 = t175;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t176;
    *(uint8_t*)0x7fff001fee26 = t177;
    *(uint8_t*)0x7fff001fee25 = t178;
    *(uint8_t*)0x7fff001fee24 = t179;
    *(uint8_t*)0x7fff001fee23 = t180;
    *(uint8_t*)0x7fff001fee22 = t181;
    *(uint8_t*)0x7fff001fee21 = t182;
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
    *(uint8_t*)0x7fff001fef2f = t183;
    *(uint8_t*)0x7fff001fef2e = t184;
    *(uint8_t*)0x7fff001fef2d = t185;
    *(uint8_t*)0x7fff001fef2c = t186;
    *(uint8_t*)0x7fff001fef2b = t187;
    *(uint8_t*)0x7fff001fef2a = t188;
    *(uint8_t*)0x7fff001fef29 = t189;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t190;
    *(uint8_t*)0x7fff001fef3e = t191;
    *(uint8_t*)0x7fff001fef3d = t192;
    *(uint8_t*)0x7fff001fef3c = t193;
    *(uint8_t*)0x7fff001fef3b = t194;
    *(uint8_t*)0x7fff001fef3a = t195;
    *(uint8_t*)0x7fff001fef39 = t196;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t197;
    *(uint8_t*)0x7fff001fef46 = t198;
    *(uint8_t*)0x7fff001fef45 = t199;
    *(uint8_t*)0x7fff001fef44 = t200;
    *(uint8_t*)0x7fff001fef43 = t201;
    *(uint8_t*)0x7fff001fef42 = t202;
    *(uint8_t*)0x7fff001fef41 = t203;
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
    *(uint8_t*)0x7fff001fef67 = t204;
    *(uint8_t*)0x7fff001fef66 = t205;
    *(uint8_t*)0x7fff001fef65 = t206;
    *(uint8_t*)0x7fff001fef64 = t207;
    *(uint8_t*)0x7fff001fef63 = t208;
    *(uint8_t*)0x7fff001fef62 = t209;
    *(uint8_t*)0x7fff001fef61 = t210;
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
    *(uint8_t*)0x7fff001fef97 = t211;
    *(uint8_t*)0x7fff001fef96 = t212;
    *(uint8_t*)0x7fff001fef95 = t213;
    *(uint8_t*)0x7fff001fef94 = t214;
    *(uint8_t*)0x7fff001fef93 = t215;
    *(uint8_t*)0x7fff001fef92 = t216;
    *(uint8_t*)0x7fff001fef91 = t217;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t218;
    *(uint8_t*)0x7fff001fef9e = t219;
    *(uint8_t*)0x7fff001fef9d = t220;
    *(uint8_t*)0x7fff001fef9c = t221;
    *(uint8_t*)0x7fff001fef9b = t222;
    *(uint8_t*)0x7fff001fef9a = t223;
    *(uint8_t*)0x7fff001fef99 = t224;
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
    *(uint8_t*)0x7fff001fefb7 = t225;
    *(uint8_t*)0x7fff001fefb6 = t226;
    *(uint8_t*)0x7fff001fefb5 = t227;
    *(uint8_t*)0x7fff001fefb4 = t228;
    *(uint8_t*)0x7fff001fefb3 = t229;
    *(uint8_t*)0x7fff001fefb2 = t230;
    *(uint8_t*)0x7fff001fefb1 = t231;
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

    // 0x1403bd841: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410c3669: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410c3677: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1410c368c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x33;
    *(uint8_t*)0x7fff001fefe6 = 0x22;
    *(uint8_t*)0x7fff001fefe5 = 0x39;
    *(uint8_t*)0x7fff001fefe4 = 0xda;
    *(uint8_t*)0x7fff001fefe3 = 0x1b;
    *(uint8_t*)0x7fff001fefe2 = 0x75;
    *(uint8_t*)0x7fff001fefe1 = 0x8d;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14095fca9: push rbp
    *(uint8_t*)0x7fff001fee37 = t204;
    *(uint8_t*)0x7fff001fee36 = t205;
    *(uint8_t*)0x7fff001fee35 = t206;
    *(uint8_t*)0x7fff001fee34 = t207;
    *(uint8_t*)0x7fff001fee33 = t208;
    *(uint8_t*)0x7fff001fee32 = t209;
    *(uint8_t*)0x7fff001fee31 = t210;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14095fcfa: cmp r13, rax
    *(bytes<0>*)<sym> = 0x95466fbe8494c04c;

    // 0x14095fd11: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc093e38c75a8937e;

    // 0x14095fd2a: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xc093e38c75a8937d;

    // 0x14095fd5c: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xd1abd580cddcbfcb;

    // 0x14095fd63: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2955;

    // 0x14095fd76: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xd1abd580cddcbfcc;

    // 0x14095fda2: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v2805;

    // 0x14095fdb6: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2985;

    // 0x14095fde0: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v2913;

    // 0x14095fdeb: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3155;

    // 0x14095fe55: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3292;

    // 0x14095fe83: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t232;
    *(uint8_t*)0x7fff001fedfe = t233;
    *(uint8_t*)0x7fff001fedfd = t234;
    *(uint8_t*)0x7fff001fedfc = t235;
    *(uint8_t*)0x7fff001fedfb = t236;
    *(uint8_t*)0x7fff001fedfa = t237;
    *(uint8_t*)0x7fff001fedf9 = t238;
    *(uint64_t*)0x7fff001fedf8 = v3352;

    // 0x14095ff26: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3377;

    // 0x14095ff6c: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x40;
    *(uint8_t*)0x7fff001fed0e = 0x7d;
    *(uint8_t*)0x7fff001fed0d = 0x53;
    *(uint8_t*)0x7fff001fed0c = 0x24;
    *(uint8_t*)0x7fff001fed0b = 0xcf;
    *(uint8_t*)0x7fff001fed0a = 0xf0;
    *(uint8_t*)0x7fff001fed09 = 0xb9;
    *(uint64_t*)0x7fff001fed08 = v3622;

    // 0x14095ffc3: cmp r15, rax
    *(bytes<0>*)<sym> = 0x6b8a47e829d3caed;

    // 0x14095ffca: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x97;
    *(uint8_t*)0x7fff001fed9e = 0x9a;
    *(uint8_t*)0x7fff001fed9d = 0xf;
    *(uint8_t*)0x7fff001fed9c = 0x57;
    *(uint8_t*)0x7fff001fed9b = 0xfb;
    *(uint8_t*)0x7fff001fed9a = 0x4a;
    *(uint8_t*)0x7fff001fed99 = 0xdf;
    *(uint64_t*)0x7fff001fed98 = v3734;

    // 0x14095ffd6: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t239;
    *(uint8_t*)0x7fff001fede6 = t240;
    *(uint8_t*)0x7fff001fede5 = t241;
    *(uint8_t*)0x7fff001fede4 = t242;
    *(uint8_t*)0x7fff001fede3 = t243;
    *(uint8_t*)0x7fff001fede2 = t244;
    *(uint8_t*)0x7fff001fede1 = t245;
    *(uint64_t*)0x7fff001fede0 = v3747;

    // 0x14095ffdf: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t246;
    *(uint8_t*)0x7fff001fedde = t247;
    *(uint8_t*)0x7fff001feddd = t248;
    *(uint8_t*)0x7fff001feddc = t249;
    *(uint8_t*)0x7fff001feddb = t250;
    *(uint8_t*)0x7fff001fedda = t251;
    *(uint8_t*)0x7fff001fedd9 = t252;
    *(uint64_t*)0x7fff001fedd8 = v3760;

    // 0x14095ffe8: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v3773;

    // 0x14095fffc: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t253;
    *(uint8_t*)0x7fff001fedb6 = t254;
    *(uint8_t*)0x7fff001fedb5 = t255;
    *(uint8_t*)0x7fff001fedb4 = t256;
    *(uint8_t*)0x7fff001fedb3 = t257;
    *(uint8_t*)0x7fff001fedb2 = t258;
    *(uint8_t*)0x7fff001fedb1 = t259;
    *(uint64_t*)0x7fff001fedb0 = v3788;

    // 0x140960008: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t260;
    *(uint8_t*)0x7fff001fed46 = t261;
    *(uint8_t*)0x7fff001fed45 = t262;
    *(uint8_t*)0x7fff001fed44 = t263;
    *(uint8_t*)0x7fff001fed43 = t264;
    *(uint8_t*)0x7fff001fed42 = t265;
    *(uint8_t*)0x7fff001fed41 = t266;
    *(uint64_t*)0x7fff001fed40 = v3801;

    // 0x140960017: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t267;
    *(uint8_t*)0x7fff001fed56 = t268;
    *(uint8_t*)0x7fff001fed55 = t269;
    *(uint8_t*)0x7fff001fed54 = t270;
    *(uint8_t*)0x7fff001fed53 = t271;
    *(uint8_t*)0x7fff001fed52 = t272;
    *(uint8_t*)0x7fff001fed51 = t273;
    *(uint64_t*)0x7fff001fed50 = v3814;

    // 0x140960026: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t274;
    *(uint8_t*)0x7fff001fed36 = t275;
    *(uint8_t*)0x7fff001fed35 = t276;
    *(uint8_t*)0x7fff001fed34 = t277;
    *(uint8_t*)0x7fff001fed33 = t278;
    *(uint8_t*)0x7fff001fed32 = t279;
    *(uint8_t*)0x7fff001fed31 = t280;
    *(uint64_t*)0x7fff001fed30 = v3827;

    // 0x140960035: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t281;
    *(uint8_t*)0x7fff001fed26 = t282;
    *(uint8_t*)0x7fff001fed25 = t283;
    *(uint8_t*)0x7fff001fed24 = t284;
    *(uint8_t*)0x7fff001fed23 = t285;
    *(uint8_t*)0x7fff001fed22 = t286;
    *(uint8_t*)0x7fff001fed21 = t287;
    *(uint64_t*)0x7fff001fed20 = v3840;

    // 0x140960044: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t288;
    *(uint8_t*)0x7fff001fed86 = t289;
    *(uint8_t*)0x7fff001fed85 = t290;
    *(uint8_t*)0x7fff001fed84 = t291;
    *(uint8_t*)0x7fff001fed83 = t292;
    *(uint8_t*)0x7fff001fed82 = t293;
    *(uint8_t*)0x7fff001fed81 = t294;
    *(uint64_t*)0x7fff001fed80 = v3853;

    // 0x140960053: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t295;
    *(uint8_t*)0x7fff001fed1e = t296;
    *(uint8_t*)0x7fff001fed1d = t297;
    *(uint8_t*)0x7fff001fed1c = t298;
    *(uint8_t*)0x7fff001fed1b = t299;
    *(uint8_t*)0x7fff001fed1a = t300;
    *(uint8_t*)0x7fff001fed19 = t301;
    *(uint64_t*)0x7fff001fed18 = v3866;

    // 0x140960062: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x95;
    *(uint8_t*)0x7fff001fed3e = 0x5;
    *(uint8_t*)0x7fff001fed3d = 0x39;
    *(uint8_t*)0x7fff001fed3c = 0xf7;
    *(uint8_t*)0x7fff001fed3b = 0xb0;
    *(uint8_t*)0x7fff001fed3a = 0xcf;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v3879;

    // 0x140960077: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3894;

    // 0x140960089: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3911;

    // 0x1409600bf: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x140960102: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t302;
    *(uint8_t*)0x7fff001fed66 = t303;
    *(uint8_t*)0x7fff001fed65 = t304;
    *(uint8_t*)0x7fff001fed64 = t305;
    *(uint8_t*)0x7fff001fed63 = t306;
    *(uint8_t*)0x7fff001fed62 = t307;
    *(uint8_t*)0x7fff001fed61 = t308;
    *(uint64_t*)0x7fff001fed60 = v4053;

    // 0x140960148: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t309;
    *(uint8_t*)0x7fff001fed6e = t310;
    *(uint8_t*)0x7fff001fed6d = t311;
    *(uint8_t*)0x7fff001fed6c = t312;
    *(uint8_t*)0x7fff001fed6b = t313;
    *(uint8_t*)0x7fff001fed6a = t314;
    *(uint8_t*)0x7fff001fed69 = t315;
    *(uint64_t*)0x7fff001fed68 = v4133;

    // 0x14096015f: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t316;
    *(uint8_t*)0x7fff001fed7e = t317;
    *(uint8_t*)0x7fff001fed7d = t318;
    *(uint8_t*)0x7fff001fed7c = t319;
    *(uint8_t*)0x7fff001fed7b = t320;
    *(uint8_t*)0x7fff001fed7a = t321;
    *(uint8_t*)0x7fff001fed79 = t322;
    *(uint64_t*)0x7fff001fed78 = v3786;

    // 0x140960198: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t323;
    *(uint8_t*)0x7fff001fed76 = t324;
    *(uint8_t*)0x7fff001fed75 = t325;
    *(uint8_t*)0x7fff001fed74 = t326;
    *(uint8_t*)0x7fff001fed73 = t327;
    *(uint8_t*)0x7fff001fed72 = t328;
    *(uint8_t*)0x7fff001fed71 = t329;
    *(uint64_t*)0x7fff001fed70 = v4226;

    // 0x1409601b8: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4269;

    // 0x1409601e6: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4321;

    // 0x1409602e1: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x33;
    *(uint8_t*)0x7fff001fedbe = 0x22;
    *(uint8_t*)0x7fff001fedbd = 0x39;
    *(uint8_t*)0x7fff001fedbc = 0xda;
    *(uint8_t*)0x7fff001fedbb = 0x1b;
    *(uint8_t*)0x7fff001fedba = 0x75;
    *(uint8_t*)0x7fff001fedb9 = 0x8d;
    *(uint64_t*)0x7fff001fedb8 = v2807;

    // 0x1409602fe: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4660;

    // 0x140960309: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0xfd;
    *(uint8_t*)0x7fff001fed8e = 0xfb;
    *(uint8_t*)0x7fff001fed8d = 0x3f;
    *(uint8_t*)0x7fff001fed8c = 0xf1;
    *(uint8_t*)0x7fff001fed8b = 0x6f;
    *(uint8_t*)0x7fff001fed8a = 0xe7;
    *(uint8_t*)0x7fff001fed89 = 0x5c;
    *(uint64_t*)0x7fff001fed88 = v4677;

    // 0x140960352: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xfa;
    *(uint8_t*)0x7fff001fed96 = 0xa0;
    *(uint8_t*)0x7fff001fed95 = 0xb;
    *(uint8_t*)0x7fff001fed94 = 0x1a;
    *(uint8_t*)0x7fff001fed93 = 0xe9;
    *(uint8_t*)0x7fff001fed92 = 0x80;
    *(uint8_t*)0x7fff001fed91 = 0xeb;
    *(uint64_t*)0x7fff001fed90 = v4764;

    // 0x14096036a: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4788;

    // 0x1409603a0: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v4437;

    // 0x140960485: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5125;

    // 0x1409604a2: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5153;

    // 0x1409604e1: mov qword ptr [rcx + r14], r10
    *(uint8_t*)0x7fff001ff00f = t330;
    *(uint8_t*)0x7fff001ff00e = t331;
    *(uint8_t*)0x7fff001ff00d = t332;
    *(uint8_t*)0x7fff001ff00c = t333;
    *(uint8_t*)0x7fff001ff00b = t334;
    *(uint8_t*)0x7fff001ff00a = t335;
    *(uint8_t*)0x7fff001ff009 = t336;
    *(uint64_t*)0x7fff001ff008 = v5212;

    // 0x1409604fc: cmp r13, rax
    *(bytes<0>*)<sym> = t337;

    // 0x14096057a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xcf;
    *(uint8_t*)0x7fff001fee1e = 0xd6;
    *(uint8_t*)0x7fff001fee1d = 0x25;
    *(uint8_t*)0x7fff001fee1c = 0xc8;
    *(uint8_t*)0x7fff001fee1b = 0x33;
    *(uint8_t*)0x7fff001fee1a = 0x46;
    *(uint8_t*)0x7fff001fee19 = 0xb3;
    *(uint64_t*)0x7fff001fee18 = v5407;

    // 0x14096059e: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5449;

    // 0x1409605a9: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5467;

    // 0x1409605e4: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5559;

    // 0x1409605f9: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t338;
    *(uint8_t*)0x7fff001fede6 = t339;
    *(uint8_t*)0x7fff001fede5 = t340;
    *(uint8_t*)0x7fff001fede4 = t341;
    *(uint8_t*)0x7fff001fede3 = t342;
    *(uint8_t*)0x7fff001fede2 = t343;
    *(uint8_t*)0x7fff001fede1 = t344;
    *(uint64_t*)0x7fff001fede0 = v5601;

    // 0x14096062f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5677;

    // 0x140960639: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5692;

    // 0x140960647: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t345;
    *(uint8_t*)0x7fff001fedde = t346;
    *(uint8_t*)0x7fff001feddd = t347;
    *(uint8_t*)0x7fff001feddc = t348;
    *(uint8_t*)0x7fff001feddb = t349;
    *(uint8_t*)0x7fff001fedda = t350;
    *(uint8_t*)0x7fff001fedd9 = t351;
    *(uint64_t*)0x7fff001fedd8 = v5716;

    // 0x140960661: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5426;

    // 0x1409606bb: movzx eax, al
    *(bytes<0>*)<sym> = t352;
    *(bytes<0>*)<sym> = t353;

    // 0x1409606d2: or eax, ecx
    *(bytes<0>*)<sym> = t354;

    // 0x1409606d4: lea edi, [r15 + rcx]
    *(bytes<0>*)<sym> = t354;

    // 0x1409606e7: and edx, ebx
    *(bytes<0>*)<sym> = t355;

    // 0x140960702: lea r9d, [rsi + rax]
    *(bytes<0>*)<sym> = t356;

    // 0x140960706: or esi, eax
    *(bytes<0>*)<sym> = t356;

    // 0x14096070a: cmp r8d, edx
    *(bytes<0>*)<sym> = t357;

    // 0x140960713: cmp edi, edx
    *(bytes<0>*)<sym> = t357;

    // 0x140960719: add r9d, ecx
    *(bytes<0>*)<sym> = t358;

    // 0x14096071f: and edx, ebx
    *(bytes<0>*)<sym> = t359;

    // 0x140960721: sub r9d, esi
    *(bytes<0>*)<sym> = t360;

    // 0x140960724: sub r9d, r14d
    *(bytes<0>*)<sym> = t361;

    // 0x140960727: and ebx, r9d
    *(bytes<0>*)<sym> = t362;

    // 0x14096073f: or r9d, r8d
    *(bytes<0>*)<sym> = t363;

    // 0x140960745: cmp r11d, edx
    *(bytes<0>*)<sym> = t364;

    // 0x14096074c: add eax, ecx
    *(bytes<0>*)<sym> = t365;

    // 0x140960751: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = t366;

    // 0x14096075a: and r11d, ecx
    *(bytes<0>*)<sym> = t367;

    // 0x14096075d: or r11d, r13d
    *(bytes<0>*)<sym> = t368;

    // 0x140960762: cmp ebx, edx
    *(bytes<0>*)<sym> = t369;

    // 0x14096076f: mov qword ptr [rcx], rbx
    *(uint8_t*)0x7fff001fee47 = 0xcf;
    *(uint8_t*)0x7fff001fee46 = 0xd6;
    *(uint8_t*)0x7fff001fee45 = 0x25;
    *(uint8_t*)0x7fff001fee44 = 0xc8;
    *(uint8_t*)0x7fff001fee43 = 0x33;
    *(uint8_t*)0x7fff001fee42 = 0x46;
    *(uint8_t*)0x7fff001fee41 = 0xb3;
    *(uint64_t*)0x7fff001fee40 = v6178;

    // 0x140960776: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t370;
    *(uint8_t*)0x7fff001fee4e = t371;
    *(uint8_t*)0x7fff001fee4d = t372;
    *(uint8_t*)0x7fff001fee4c = t373;
    *(uint8_t*)0x7fff001fee4b = t374;
    *(uint8_t*)0x7fff001fee4a = t375;
    *(uint8_t*)0x7fff001fee49 = t376;
    *(uint64_t*)0x7fff001fee48 = v6191;

    // 0x14096077e: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t377;
    *(uint8_t*)0x7fff001fee76 = t378;
    *(uint8_t*)0x7fff001fee75 = t379;
    *(uint8_t*)0x7fff001fee74 = t380;
    *(uint8_t*)0x7fff001fee73 = t381;
    *(uint8_t*)0x7fff001fee72 = t382;
    *(uint8_t*)0x7fff001fee71 = t383;
    *(uint64_t*)0x7fff001fee70 = v6204;

    // 0x140960782: mov qword ptr [rcx + 0x48], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v5801;

    // 0x140960786: mov qword ptr [rcx + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t384;
    *(uint8_t*)0x7fff001fee96 = t385;
    *(uint8_t*)0x7fff001fee95 = t386;
    *(uint8_t*)0x7fff001fee94 = t387;
    *(uint8_t*)0x7fff001fee93 = t388;
    *(uint8_t*)0x7fff001fee92 = t389;
    *(uint8_t*)0x7fff001fee91 = t390;
    *(uint64_t*)0x7fff001fee90 = v5885;

    // 0x140960790: add esi, r14d
    *(bytes<0>*)<sym> = t391;

    // 0x140960793: neg esi
    *(bytes<0>*)<sym> = t392;

    // 0x140960797: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t393;

    // 0x1409607a0: and ecx, r14d
    *(bytes<0>*)<sym> = t394;

    // 0x1409607a3: or ecx, eax
    *(bytes<0>*)<sym> = t395;

    // 0x1409607a5: add ecx, r9d
    *(bytes<0>*)<sym> = t396;

    // 0x1409607a8: add r15d, r8d
    *(bytes<0>*)<sym> = t363;

    // 0x1409607ab: add r15d, r11d
    *(bytes<0>*)<sym> = t397;

    // 0x1409607ae: sub r15d, ecx
    *(bytes<0>*)<sym> = t398;

    // 0x1409607d7: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t399;
    *(uint8_t*)0x7fff001feece = t400;
    *(uint8_t*)0x7fff001feecd = t401;
    *(uint8_t*)0x7fff001feecc = t402;
    *(uint8_t*)0x7fff001feecb = t403;
    *(uint8_t*)0x7fff001feeca = t404;
    *(uint8_t*)0x7fff001feec9 = t405;
    *(uint64_t*)0x7fff001feec8 = v6368;

    // 0x1409607f0: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t406;
    *(uint8_t*)0x7fff001fef2e = t407;
    *(uint8_t*)0x7fff001fef2d = t408;
    *(uint8_t*)0x7fff001fef2c = t409;
    *(uint8_t*)0x7fff001fef2b = t410;
    *(uint8_t*)0x7fff001fef2a = t411;
    *(uint8_t*)0x7fff001fef29 = t412;
    *(uint64_t*)0x7fff001fef28 = v6401;

    // 0x14096084c: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6501;

    // 0x14096086c: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t413;
    *(uint8_t*)0x7fff001fef46 = t414;
    *(uint8_t*)0x7fff001fef45 = t415;
    *(uint8_t*)0x7fff001fef44 = t416;
    *(uint8_t*)0x7fff001fef43 = t417;
    *(uint8_t*)0x7fff001fef42 = t418;
    *(uint8_t*)0x7fff001fef41 = t419;
    *(uint64_t*)0x7fff001fef40 = v6536;

    // 0x140960897: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t420;
    *(uint8_t*)0x7fff001fef96 = t421;
    *(uint8_t*)0x7fff001fef95 = t422;
    *(uint8_t*)0x7fff001fef94 = t423;
    *(uint8_t*)0x7fff001fef93 = t424;
    *(uint8_t*)0x7fff001fef92 = t425;
    *(uint8_t*)0x7fff001fef91 = t426;
    *(uint64_t*)0x7fff001fef90 = v6571;

    // 0x1409608be: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6618;

    // 0x1409608ff: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xcf;
    *(uint8_t*)0x7fff001fefde = 0x76;
    *(uint8_t*)0x7fff001fefdd = 0xca;
    *(uint8_t*)0x7fff001fefdc = 0xb1;
    *(uint8_t*)0x7fff001fefdb = 0xb8;
    *(uint8_t*)0x7fff001fefda = 0xa0;
    *(uint8_t*)0x7fff001fefd9 = 0xe3;
    *(uint64_t*)0x7fff001fefd8 = v6675;

    // 0x14043297a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x29;
    *(uint64_t*)0x7fff001fee38 = 0x14043297f;

    // 0x140432987: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x29;
    *(uint64_t*)0x7fff001feff8 = 0x14043298b;

    // 0x1862: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
