# Devirtualized pseudocode — chain bdll_1803f048a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f048a` |
| seed | `0xcb2946903bf7404` |
| insns_emulated | `4000` |
| expected_insns | `1166` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x15a8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1078 |
| raw mem_writes | 6932 |
| stmts after lifting | 8010 |
| constant-only writes before fold | 6968 |
| constant-only writes after fold  | 6968 |
| byte-stores coalesced | 140 |
| stmts killed by DCE | 6268 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x18031d900
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x15aa
```

## CSE common sub-expressions

```
    t1 = (v3255 * v3011)
    t2 = (v3274 & v3272)
    t3 = (v3296 & v3272)
    t4 = (v3305 + 0x14)
    t5 = (v3322 >> 0x23)
    t6 = zext<?>(v3342)
    t7 = concat(0x0, (((~(v3360) & ~(v3364)) == 1) ? 0x1 : 0x0))
    t8 = (v3307 & v3272)
    t9 = zext<?>(v3383)
   t10 = (v3384 << 0x23)
   t11 = (v3368 - v2906)
   t12 = (v3399 + v3392)
   t13 = (v3428 * v3052)
   t14 = (v3430 + v3065)
   t15 = (v3434 & v3417)
   t16 = (v3443 + 0x38)
   t17 = (v3445 & v3417)
   t18 = (v3430 >> 0x25)
   t19 = zext<?>(v3487)
   t20 = concat(0x0, (((~(v3522) & ~(v3526)) == 1) ? 0x1 : 0x0))
   t21 = zext<?>(v3538)
   t22 = (v3539 << 0x25)
   t23 = (v3547 | v3464)
   t24 = (v4316 & v4318)
   t25 = (v4327 + 0x14)
   t26 = (v4329 & v4318)
   t27 = zext<?>(v4351)
   t28 = concat(0x0, (((~(v4369) & ~(v4373)) == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v4398)
   t30 = (v4399 << 0x23)
   t31 = (v4337 - v3407)
   t32 = (v4414 + v4407)
   t33 = (v4609 ^ v4605)
   t34 = (v4611 * v4605)
   t35 = (v4622 >> 0x3c)
   t36 = (v4631 >> 0x20)
   t37 = (v4633 >> (zext<64>(extract<7:0>(v4624)) & 0x3f))
   t38 = (v4640 ^ v4618)
   t39 = (v4314 ^ v4654)
   t40 = (v4656 * v4654)
   t41 = (v4667 >> 0x3c)
   t42 = (v4676 >> 0x20)
   t43 = (v4678 >> (zext<64>(extract<7:0>(v4669)) & 0x3f))
   t44 = (v4647 * v4605)
   t45 = (v4685 ^ v4663)
   t46 = (v4696 * v4654)
   t47 = (v4692 ^ v4703)
   t48 = (v4716 ^ v4714)
   t49 = (v4718 * v4714)
   t50 = (v4729 >> 0x3c)
   t51 = (v4738 >> 0x20)
   t52 = (v4740 >> (zext<64>(extract<7:0>(v4731)) & 0x3f))
   t53 = (v4754 ^ v4707)
   t54 = (v4747 ^ v4725)
   t55 = (v4763 * v4714)
   t56 = (v4770 ^ v4703)
   t57 = (v4792 ^ v4785)
   t58 = (v4794 | v4756)
   t59 = concat(0x0, ((v4825 == 1) ? 0x1 : 0x0))
   t60 = (v4607 ^ v4840)
   t61 = (v4842 * v4840)
   t62 = (v4853 >> 0x3c)
   t63 = (v4862 >> 0x20)
   t64 = (v4864 >> (zext<64>(extract<7:0>(v4855)) & 0x3f))
   t65 = (v4871 ^ v4849)
   t66 = (v4882 * v4840)
   t67 = (v4889 ^ v4703)
   t68 = (v4900 ^ v4893)
   t69 = concat(0x0, ((v4907 == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v4924)
   t71 = (v4597 * v4925)
   t72 = (v4932 + v4805)
   t73 = (v4989 * v4936)
   t74 = (v4997 + v4805)
   t75 = (v5051 * v4936)
   t76 = (v5059 + v4805)
   t77 = (v5122 * v5063)
   t78 = (v5130 + v4805)
   t79 = (v5272 - v5270)
   t80 = (v5282 - v5263)
   t81 = (v5294 + v5286)
   t82 = (v5253 * v5412)
   t83 = (v5414 + v5418)
   t84 = (v5404 * v5412)
   t85 = (v5428 + v5418)
   t86 = (v5284 - v5510)
   t87 = (v5525 + v5517)
   t88 = (v5968 ^ v5964)
   t89 = (v5970 * v5964)
   t90 = (v5981 >> 0x3c)
   t91 = (v5990 >> 0x20)
   t92 = (v5992 >> (zext<64>(extract<7:0>(v5983)) & 0x3f))
   t93 = (v5999 ^ v5977)
   t94 = (v6015 ^ v6013)
   t95 = (v6017 * v6013)
   t96 = (v6028 >> 0x3c)
   t97 = (v6037 >> 0x20)
   t98 = (v6039 >> (zext<64>(extract<7:0>(v6030)) & 0x3f))
   t99 = (v6006 * v5964)
  t100 = (v6046 ^ v6024)
  t101 = (v6057 * v6013)
  t102 = (v6064 ^ v6053)
  t103 = (v6077 ^ v6075)
  t104 = (v6079 * v6075)
  t105 = (v6090 >> 0x3c)
  t106 = (v6099 >> 0x20)
  t107 = (v6101 >> (zext<64>(extract<7:0>(v6092)) & 0x3f))
  t108 = (v6115 ^ v6068)
  t109 = (v6108 ^ v6086)
  t110 = (v6124 * v6075)
  t111 = (v6131 ^ v6053)
  t112 = (v6142 ^ v6135)
  t113 = (v6144 | v6117)
  t114 = (v6173 ^ v6171)
  t115 = (v6175 * v6171)
  t116 = (v6186 >> 0x3c)
  t117 = (v6195 >> 0x20)
  t118 = (v6197 >> (zext<64>(extract<7:0>(v6188)) & 0x3f))
  t119 = (v6204 ^ v6182)
  t120 = (v6211 * v6171)
  t121 = (v6218 ^ v6053)
  t122 = (v6284 ^ v6222)
  t123 = concat(0x0, ((v6298 == 1) ? 0x1 : 0x0))
  t124 = (v6293 | v6158)
  t125 = concat(0x0, ((v6314 == 0) ? 0x1 : 0x0))
  t126 = (v6441 ^ v6439)
  t127 = (v6443 * v6439)
  t128 = (v6454 >> 0x3c)
  t129 = (v6463 >> 0x20)
  t130 = (v6465 >> (zext<64>(extract<7:0>(v6456)) & 0x3f))
  t131 = (v6472 ^ v6450)
  t132 = (v6511 * v6439)
  t133 = (v6518 ^ v4703)
  t134 = (v6598 ^ v6594)
  t135 = (v6600 * v6594)
  t136 = (v6611 >> 0x3c)
  t137 = (v6620 >> 0x20)
  t138 = (v6622 >> (zext<64>(extract<7:0>(v6613)) & 0x3f))
  t139 = (v6636 + v6586)
  t140 = (v6629 ^ v6607)
  t141 = (v6646 * v6594)
  t142 = (v6659 ^ v6657)
  t143 = (v6661 * v6657)
  t144 = (v6672 >> 0x3c)
  t145 = (v6681 >> 0x20)
  t146 = (v6683 >> (zext<64>(extract<7:0>(v6674)) & 0x3f))
  t147 = (v6690 ^ v6668)
  t148 = (v6697 * v6657)
  t149 = (v6704 ^ v6653)
  t150 = concat(0x9df51f1a2e4386, ((v6747 == 1) ? 0x1 : 0x0))
  t151 = (v6759 ^ v6755)
  t152 = (v6761 * v6755)
  t153 = (v6772 >> 0x3c)
  t154 = (v6781 >> 0x20)
  t155 = (v6783 >> (zext<64>(extract<7:0>(v6774)) & 0x3f))
  t156 = (v6790 ^ v6768)
  t157 = (v6797 * v6755)
  t158 = (v6804 ^ v6653)
  t159 = concat(extract<63:8>(v5966), ((v6823 == 1) ? 0x1 : 0x0))
  t160 = (v6833 ^ v6831)
  t161 = (v6835 * v6831)
  t162 = (v6846 >> 0x3c)
  t163 = (v6855 >> 0x20)
  t164 = (v6857 >> (zext<64>(extract<7:0>(v6848)) & 0x3f))
  t165 = (v6864 ^ v6842)
  t166 = (v6886 * v6831)
  t167 = (v6893 ^ v6653)
  t168 = concat(extract<63:8>(v6897), ((v6912 == 1) ? 0x1 : 0x0))
  t169 = (v6922 ^ v6920)
  t170 = (v6924 * v6920)
  t171 = (v6935 >> 0x3c)
  t172 = (v6944 >> 0x20)
  t173 = (v6946 >> (zext<64>(extract<7:0>(v6937)) & 0x3f))
  t174 = (v6953 ^ v6931)
  t175 = (v6977 * v6920)
  t176 = (v6984 ^ v6653)
  t177 = (v7027 + v7019)
  t178 = concat(extract<63:8>(v5966), (((v6823 == 1) ? 0x1 : 0x0) & ((v6747 == 1) ? 0x1 : 0x0)))
  t179 = concat(extract<63:8>(v5966), ((((v6823 == 1) ? 0x1 : 0x0) & ((v6747 == 1) ? 0x1 : 0x0)) & ((v6912 == 1) ? 0x1 : 0x0)))
  t180 = zext<?>(v7084)
  t181 = (v7119 - v7112)
  t182 = (v7129 + v7121)
  t183 = (v7264 - v7256)
  t184 = (v7274 + v7266)
  t185 = (v7310 + v7302)
  t186 = (v7329 - v7256)
  t187 = (v7331 + v7322)
  t188 = (v7405 + v7397)
  t189 = concat(0x0, ((v7524 == 1) ? 0x1 : 0x0))
  t190 = zext<?>(v7528)
  t191 = zext<?>(v7531)
  t192 = zext<?>(v7539)
  t193 = zext<?>(v7574)
  t194 = (v7582 * v3052)
  t195 = zext<?>(v7588)
  t196 = (v7584 * v7596)
  t197 = (v7603 + v3430)
  t198 = (v7624 - v7617)
  t199 = (v7634 + v7626)
  t200 = (v7677 * v7596)
  t201 = (v7683 + v7679)
  t202 = (v7685 * v3080)
  t203 = (v7847 * v7596)
  t204 = (v7853 + v7849)
  t205 = (v7855 * v3119)
  t206 = (v8154 * v7596)
  t207 = (v8160 + v8156)
  t208 = (v8162 * v3145)
  t209 = concat(0x0, ((v6912 == 1) ? 0x1 : 0x0))
  t210 = concat(0x0, (((v6912 == 1) ? 0x1 : 0x0) & ((v6747 == 1) ? 0x1 : 0x0)))
  t211 = concat(0x0, ((((v6912 == 1) ? 0x1 : 0x0) & ((v6747 == 1) ? 0x1 : 0x0)) & ((v6823 == 1) ? 0x1 : 0x0)))
  t212 = zext<?>(v8217)
  t213 = (v8227 | v4820)
  t214 = concat(extract<63:8>(v8170), ((v8234 == 0) ? 0x1 : 0x0))
  t215 = concat(extract<63:8>(v8170), (((v8234 == 0) ? 0x1 : 0x0) | 0x1))
  t216 = zext<?>(v8405)
  t217 = (v8192 * v8408)
  t218 = (v8408 * v8180)
  t219 = (v8419 + v8176)
  t220 = (v8415 + zext<?>(v8425))
  t221 = (v8513 + v8511)
  t222 = zext<?>(v8820)
  t223 = extract<63:56>(v2059)
  t224 = extract<55:48>(v2059)
  t225 = extract<47:40>(v2059)
  t226 = extract<39:32>(v2059)
  t227 = extract<31:24>(v2059)
  t228 = extract<23:16>(v2059)
  t229 = extract<15:8>(v2059)
  t230 = extract<63:56>(v2050)
  t231 = extract<55:48>(v2050)
  t232 = extract<47:40>(v2050)
  t233 = extract<39:32>(v2050)
  t234 = extract<31:24>(v2050)
  t235 = extract<23:16>(v2050)
  t236 = extract<15:8>(v2050)
  t237 = extract<63:56>(v2056)
  t238 = extract<55:48>(v2056)
  t239 = extract<47:40>(v2056)
  t240 = extract<39:32>(v2056)
  t241 = extract<31:24>(v2056)
  t242 = extract<23:16>(v2056)
  t243 = extract<15:8>(v2056)
  t244 = extract<63:56>(v2048)
  t245 = extract<55:48>(v2048)
  t246 = extract<47:40>(v2048)
  t247 = extract<39:32>(v2048)
  t248 = extract<31:24>(v2048)
  t249 = extract<23:16>(v2048)
  t250 = extract<15:8>(v2048)
  t251 = extract<63:56>(v2049)
  t252 = extract<55:48>(v2049)
  t253 = extract<47:40>(v2049)
  t254 = extract<39:32>(v2049)
  t255 = extract<31:24>(v2049)
  t256 = extract<23:16>(v2049)
  t257 = extract<15:8>(v2049)
  t258 = extract<63:56>(v2055)
  t259 = extract<55:48>(v2055)
  t260 = extract<47:40>(v2055)
  t261 = extract<39:32>(v2055)
  t262 = extract<31:24>(v2055)
  t263 = extract<23:16>(v2055)
  t264 = extract<15:8>(v2055)
  t265 = extract<63:56>(v2054)
  t266 = extract<55:48>(v2054)
  t267 = extract<47:40>(v2054)
  t268 = extract<39:32>(v2054)
  t269 = extract<31:24>(v2054)
  t270 = extract<23:16>(v2054)
  t271 = extract<15:8>(v2054)
  t272 = extract<63:56>(v2051)
  t273 = extract<55:48>(v2051)
  t274 = extract<47:40>(v2051)
  t275 = extract<39:32>(v2051)
  t276 = extract<31:24>(v2051)
  t277 = extract<23:16>(v2051)
  t278 = extract<15:8>(v2051)
  t279 = extract<63:56>(v2247)
  t280 = extract<55:48>(v2247)
  t281 = extract<47:40>(v2247)
  t282 = extract<39:32>(v2247)
  t283 = extract<31:24>(v2247)
  t284 = extract<23:16>(v2247)
  t285 = extract<15:8>(v2247)
  t286 = extract<63:56>(v2058)
  t287 = extract<55:48>(v2058)
  t288 = extract<47:40>(v2058)
  t289 = extract<39:32>(v2058)
  t290 = extract<31:24>(v2058)
  t291 = extract<23:16>(v2058)
  t292 = extract<15:8>(v2058)
  t293 = extract<63:56>(v2053)
  t294 = extract<55:48>(v2053)
  t295 = extract<47:40>(v2053)
  t296 = extract<39:32>(v2053)
  t297 = extract<31:24>(v2053)
  t298 = extract<23:16>(v2053)
  t299 = extract<15:8>(v2053)
  t300 = extract<63:56>(v2057)
  t301 = extract<55:48>(v2057)
  t302 = extract<47:40>(v2057)
  t303 = extract<39:32>(v2057)
  t304 = extract<31:24>(v2057)
  t305 = extract<23:16>(v2057)
  t306 = extract<15:8>(v2057)
  t307 = extract<63:56>(v2805)
  t308 = extract<55:48>(v2805)
  t309 = extract<47:40>(v2805)
  t310 = extract<39:32>(v2805)
  t311 = extract<31:24>(v2805)
  t312 = extract<23:16>(v2805)
  t313 = extract<15:8>(v2805)
  t314 = extract<63:56>(v2818)
  t315 = extract<55:48>(v2818)
  t316 = extract<47:40>(v2818)
  t317 = extract<39:32>(v2818)
  t318 = extract<31:24>(v2818)
  t319 = extract<23:16>(v2818)
  t320 = extract<15:8>(v2818)
  t321 = extract<63:56>(v3011)
  t322 = extract<55:48>(v3011)
  t323 = extract<47:40>(v3011)
  t324 = extract<39:32>(v3011)
  t325 = extract<31:24>(v3011)
  t326 = extract<23:16>(v3011)
  t327 = extract<15:8>(v3011)
  t328 = extract<63:56>(v3026)
  t329 = extract<55:48>(v3026)
  t330 = extract<47:40>(v3026)
  t331 = extract<39:32>(v3026)
  t332 = extract<31:24>(v3026)
  t333 = extract<23:16>(v3026)
  t334 = extract<15:8>(v3026)
  t335 = extract<63:56>(v3039)
  t336 = extract<55:48>(v3039)
  t337 = extract<47:40>(v3039)
  t338 = extract<39:32>(v3039)
  t339 = extract<31:24>(v3039)
  t340 = extract<23:16>(v3039)
  t341 = extract<15:8>(v3039)
  t342 = extract<63:56>(v3052)
  t343 = extract<55:48>(v3052)
  t344 = extract<47:40>(v3052)
  t345 = extract<39:32>(v3052)
  t346 = extract<31:24>(v3052)
  t347 = extract<23:16>(v3052)
  t348 = extract<15:8>(v3052)
  t349 = extract<63:56>(v3067)
  t350 = extract<55:48>(v3067)
  t351 = extract<47:40>(v3067)
  t352 = extract<39:32>(v3067)
  t353 = extract<31:24>(v3067)
  t354 = extract<23:16>(v3067)
  t355 = extract<15:8>(v3067)
  t356 = extract<63:56>(v3080)
  t357 = extract<55:48>(v3080)
  t358 = extract<47:40>(v3080)
  t359 = extract<39:32>(v3080)
  t360 = extract<31:24>(v3080)
  t361 = extract<23:16>(v3080)
  t362 = extract<15:8>(v3080)
  t363 = extract<63:56>(v3106)
  t364 = extract<55:48>(v3106)
  t365 = extract<47:40>(v3106)
  t366 = extract<39:32>(v3106)
  t367 = extract<31:24>(v3106)
  t368 = extract<23:16>(v3106)
  t369 = extract<15:8>(v3106)
  t370 = extract<63:56>(v3119)
  t371 = extract<55:48>(v3119)
  t372 = extract<47:40>(v3119)
  t373 = extract<39:32>(v3119)
  t374 = extract<31:24>(v3119)
  t375 = extract<23:16>(v3119)
  t376 = extract<15:8>(v3119)
  t377 = extract<63:56>(v3145)
  t378 = extract<55:48>(v3145)
  t379 = extract<47:40>(v3145)
  t380 = extract<39:32>(v3145)
  t381 = extract<31:24>(v3145)
  t382 = extract<23:16>(v3145)
  t383 = extract<15:8>(v3145)
  t384 = extract<63:56>(v3257)
  t385 = extract<55:48>(v3257)
  t386 = extract<47:40>(v3257)
  t387 = extract<39:32>(v3257)
  t388 = extract<31:24>(v3257)
  t389 = extract<23:16>(v3257)
  t390 = extract<15:8>(v3257)
  t391 = extract<63:56>(v3276)
  t392 = extract<55:48>(v3276)
  t393 = extract<47:40>(v3276)
  t394 = extract<39:32>(v3276)
  t395 = extract<31:24>(v3276)
  t396 = extract<23:16>(v3276)
  t397 = extract<15:8>(v3276)
  t398 = extract<63:56>(v3324)
  t399 = extract<55:48>(v3324)
  t400 = extract<47:40>(v3324)
  t401 = extract<39:32>(v3324)
  t402 = extract<31:24>(v3324)
  t403 = extract<23:16>(v3324)
  t404 = extract<15:8>(v3324)
  t405 = extract<31:0>(v3324)
  t406 = (v3283 - v3298)
  t407 = (v3368 - 0x14)
  t408 = ((extract<31:0>(v3366) + v3342) + zext<?>(v3377))
  t409 = extract<63:56>(v3430)
  t410 = extract<55:48>(v3430)
  t411 = extract<47:40>(v3430)
  t412 = extract<39:32>(v3430)
  t413 = extract<31:24>(v3430)
  t414 = extract<23:16>(v3430)
  t415 = extract<15:8>(v3430)
  t416 = (extract<31:0>(v3480) + 0x3ff)
  t417 = (v3421 - v3436)
  t418 = (v3464 - v3436)
  t419 = ((extract<31:0>(v3528) + v3487) + zext<?>(v3532))
  t420 = (v3276 - v4320)
  t421 = (v4337 - v4320)
  t422 = ((extract<31:0>(v4375) + v4351) + zext<?>(v4392))
  t423 = extract<63:56>(v4703)
  t424 = extract<55:48>(v4703)
  t425 = extract<47:40>(v4703)
  t426 = extract<39:32>(v4703)
  t427 = extract<31:24>(v4703)
  t428 = extract<23:16>(v4703)
  t429 = extract<15:8>(v4703)
  t430 = extract<63:56>(v4820)
  t431 = extract<55:48>(v4820)
  t432 = extract<47:40>(v4820)
  t433 = extract<39:32>(v4820)
  t434 = extract<31:24>(v4820)
  t435 = extract<23:16>(v4820)
  t436 = extract<15:8>(v4820)
  t437 = extract<63:56>(v4902)
  t438 = extract<55:48>(v4902)
  t439 = extract<47:40>(v4902)
  t440 = extract<39:32>(v4902)
  t441 = extract<31:24>(v4902)
  t442 = extract<23:16>(v4902)
  t443 = extract<15:8>(v4902)
  t444 = (extract<31:0>(v4922) & extract<31:0>(v4838))
  t445 = extract<63:56>(v4936)
  t446 = extract<55:48>(v4936)
  t447 = extract<47:40>(v4936)
  t448 = extract<39:32>(v4936)
  t449 = extract<31:24>(v4924)
  t450 = extract<23:16>(v4924)
  t451 = extract<15:8>(v4924)
  t452 = extract<63:56>(v6151)
  t453 = extract<55:48>(v6151)
  t454 = extract<47:40>(v6151)
  t455 = extract<39:32>(v6151)
  t456 = extract<31:24>(v6151)
  t457 = extract<23:16>(v6151)
  t458 = extract<15:8>(v6151)
  t459 = ((v6298 == 1) ? 0x1 : 0x0)
  t460 = extract<31:0>(v6300)
  t461 = extract<63:56>(v6522)
  t462 = extract<55:48>(v6522)
  t463 = extract<47:40>(v6522)
  t464 = extract<39:32>(v6522)
  t465 = extract<31:24>(v6522)
  t466 = extract<23:16>(v6522)
  t467 = extract<15:8>(v6522)
  t468 = (v6732 - v6739)
  t469 = (v6808 - v6815)
  t470 = (v6897 - v6904)
  t471 = ((((v6823 == 1) ? 0x1 : 0x0) & ((v6747 == 1) ? 0x1 : 0x0)) & ((v6912 == 1) ? 0x1 : 0x0))
  t472 = zext<?>(v7083)
  t473 = (v7528 & extract<31:0>(v7526))
  t474 = (v7531 | 0x1)
  t475 = (0x9 & v7539)
  t476 = (v7574 & 0x1)
  t477 = extract<63:56>(v7693)
  t478 = extract<55:48>(v7693)
  t479 = extract<47:40>(v7693)
  t480 = extract<39:32>(v7693)
  t481 = extract<31:24>(v7693)
  t482 = extract<23:16>(v7693)
  t483 = extract<15:8>(v7693)
  t484 = ((((v6912 == 1) ? 0x1 : 0x0) & ((v6747 == 1) ? 0x1 : 0x0)) & ((v6823 == 1) ? 0x1 : 0x0))
  t485 = zext<?>(v8216)
  t486 = extract<63:56>(v7607)
  t487 = extract<55:48>(v7607)
  t488 = extract<47:40>(v7607)
  t489 = extract<39:32>(v7607)
  t490 = extract<31:24>(v7607)
  t491 = extract<23:16>(v7607)
  t492 = extract<15:8>(v7607)
  t493 = extract<63:56>(v8327)
  t494 = extract<55:48>(v8327)
  t495 = extract<47:40>(v8327)
  t496 = extract<39:32>(v8327)
  t497 = extract<31:24>(v8327)
  t498 = extract<23:16>(v8327)
  t499 = extract<15:8>(v8327)
  t500 = extract<63:56>(v7895)
  t501 = extract<55:48>(v7895)
  t502 = extract<47:40>(v7895)
  t503 = extract<39:32>(v7895)
  t504 = extract<31:24>(v7895)
  t505 = extract<23:16>(v7895)
  t506 = extract<15:8>(v7895)
  t507 = extract<63:56>(v7863)
  t508 = extract<55:48>(v7863)
  t509 = extract<47:40>(v7863)
  t510 = extract<39:32>(v7863)
  t511 = extract<31:24>(v7863)
  t512 = extract<23:16>(v7863)
  t513 = extract<15:8>(v7863)
  t514 = extract<63:56>(v8170)
  t515 = extract<55:48>(v8170)
  t516 = extract<47:40>(v8170)
  t517 = extract<39:32>(v8170)
  t518 = extract<31:24>(v8170)
  t519 = extract<23:16>(v8170)
  t520 = extract<15:8>(v8170)
  t521 = (((v8234 == 0) ? 0x1 : 0x0) | 0x1)
  t522 = zext<?>(v8404)
  t523 = extract<63:56>(v8423)
  t524 = extract<55:48>(v8423)
  t525 = extract<47:40>(v8423)
  t526 = extract<39:32>(v8423)
  t527 = extract<31:24>(v8423)
  t528 = extract<23:16>(v8423)
  t529 = extract<15:8>(v8423)
  t530 = extract<63:56>(v8431)
  t531 = extract<55:48>(v8431)
  t532 = extract<47:40>(v8431)
  t533 = extract<39:32>(v8431)
  t534 = extract<31:24>(v8431)
  t535 = extract<23:16>(v8431)
  t536 = extract<15:8>(v8431)
  t537 = concat(v8451, v8452, v8453, v8454, v8455, v8456, v8457, v8458, v8440, v8441, v8442, v8443, v8444, v8445, v8446, v8447)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181350f18: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ecda7b: mov rbp, rsp
    rbp = v2770;

    // 0x180ecda85: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180ecda90: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180ecda99: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180ecdaa5: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x180ecdab1: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x180ecdaf0: mov rdi, rdx
    rdi = v2844;

    // 0x180ecdafe: mov rcx, r9
    rcx = v2906;

    // 0x180ecdb22: add rax, rdx
    rax = v2951;

    // 0x180ecdb45: mov r11, rdi
    r11 = v2902;

    // 0x180ecdb4c: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x180ecdb5c: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180ecdb6b: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180ecdb77: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x180ecdb86: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x180ecdb8e: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180ecdb9a: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180ecdbb8: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180ecdbc7: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180ecdbd6: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180ecdbe5: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180ecdc3e: mov rax, r10
    rax = v3065;

    // 0x180ecdc52: mov rbx, rsi
    rbx = v3024;

    // 0x180ecdc63: imul rsi, rdx
    rsi = t1;

    // 0x180ecdc75: mov rax, rsi
    rax = v3257;

    // 0x180ecdc78: and rax, r13
    rax = t2;

    // 0x180ecdc7b: mov r11, rax
    r11 = v3276;

    // 0x180ecdc82: lea rdx, [rcx + rsi]
    rdx = v3257;

    // 0x180ecdc86: and rdx, r13
    rdx = t3;

    // 0x180ecdc89: lea rax, [rcx + rsi]
    rax = v3257;

    // 0x180ecdc8d: add rax, 0x14
    rax = t4;

    // 0x180ecdc95: mov r15, rsi
    r15 = v3257;

    // 0x180ecdc98: shr r15, 0x23
    r15 = t5;

    // 0x180ecdca3: add ecx, r15d
    rcx = t6;

    // 0x180ecdcab: seta sil
    rsi = t7;

    // 0x180ecdcaf: and rax, r13
    rax = t8;

    // 0x180ecdcb6: adc esi, ecx
    rsi = t9;

    // 0x180ecdcb8: shl rsi, 0x23
    rsi = t10;

    // 0x180ecdcbc: sub rax, r9
    rax = t11;

    // 0x180ecdcbf: mov r13, r9
    r13 = v2906;

    // 0x180ecdcc2: add rax, rsi
    rax = t12;

    // 0x180ecdccf: mov rdx, r10
    rdx = v3065;

    // 0x180ecdcdf: imul r11, rdi
    r11 = t13;

    // 0x180ecdce3: lea rsi, [r11 + r10]
    rsi = t14;

    // 0x180ecdce7: and rsi, rcx
    rsi = t15;

    // 0x180ecdcea: lea r9, [r11 + r10]
    r9 = t14;

    // 0x180ecdcee: add r9, 0x38
    r9 = t16;

    // 0x180ecdcf9: and r9, rcx
    r9 = t17;

    // 0x180ecdcfc: mov rcx, r10
    rcx = v3065;

    // 0x180ecdd03: shr r11, 0x25
    r11 = t18;

    // 0x180ecdd07: add r11d, ecx
    r11 = t19;

    // 0x180ecdd0e: mov rdi, rbx
    rdi = v3251;

    // 0x180ecdd1a: seta cl
    rcx = t20;

    // 0x180ecdd20: adc ecx, r11d
    rcx = t21;

    // 0x180ecdd23: shl rcx, 0x25
    rcx = t22;

    // 0x180ecdd27: or rcx, r9
    rcx = t23;

    // 0x180ecdd2a: sub rcx, r14
    rcx = v3554;

    // 0x180ecdd3b: mov r8, qword ptr [rbp - 0x10]
    r8 = v2902;

    // 0x180ecdd45: sub rdx, r14
    rdx = v3584;

    // 0x180ecdd4f: sub rdx, rcx
    rdx = v3592;

    // 0x180ecdd63: add rcx, r14
    rcx = v3186;

    // 0x180ecdd78: mov rsi, r11
    rsi = v3643;

    // 0x180ecdd7b: xor rsi, rax
    rsi = v3645;

    // 0x180ecdd82: mov rcx, rsi
    rcx = v3656;

    // 0x180ecdd89: mov rdx, rsi
    rdx = v3656;

    // 0x180ecdda4: mov rsi, r11
    rsi = v3643;

    // 0x180ecdda7: xor rsi, rax
    rsi = v3696;

    // 0x180ecddae: mov rcx, rsi
    rcx = v3707;

    // 0x180ecddbc: mov r12, rsi
    r12 = v3707;

    // 0x180ecde1d: mov rax, r11
    rax = v3643;

    // 0x180ecde20: xor rax, rdi
    rax = v3829;

    // 0x180ecde27: mov rcx, rax
    rcx = v3840;

    // 0x180ecde2e: mov r12, rax
    r12 = v3840;

    // 0x180ecde42: mov rdi, rdx
    rdi = v3692;

    // 0x180ecde72: mov rdx, r11
    rdx = v3643;

    // 0x180ecde75: xor rdx, r8
    rdx = v3937;

    // 0x180ecde7c: mov rcx, rdx
    rcx = v3948;

    // 0x180ecde83: mov r12, rdx
    r12 = v3948;

    // 0x180ecdecf: imul rax, rdx
    rax = v4066;

    // 0x180ecded3: mov r8, rdx
    r8 = v4048;

    // 0x180ecdeda: mov r12, r13
    r12 = v3407;

    // 0x180ecdee9: mov rdi, r10
    rdi = v3065;

    // 0x180ecdeef: mov rax, qword ptr [rbp - 0xe8]
    rax = v2872;

    // 0x180ecdef6: mov r9, qword ptr [rbp - 0x40]
    r9 = v3251;

    // 0x180ecdefa: or rax, r9
    rax = v4129;

    // 0x180ecdefd: imul r14, rax
    r14 = v4103;

    // 0x180ecdf0e: mov r10, qword ptr [rbp - 0x10]
    r10 = v2902;

    // 0x180ecdf54: imul rsi, r8
    rsi = v4213;

    // 0x180ecdf5b: imul rdx, rax
    rdx = v4227;

    // 0x180ecdf7c: mov r15, r10
    r15 = v4154;

    // 0x180ecdf96: mov r12, qword ptr [rbp - 0x38]
    r12 = v3257;

    // 0x180ecdf9a: lea rax, [r11 + r12]
    rax = v4314;

    // 0x180ecdfa8: and rax, r8
    rax = t24;

    // 0x180ecdfab: lea rsi, [r11 + r12]
    rsi = v4314;

    // 0x180ecdfaf: add rsi, 0x14
    rsi = t25;

    // 0x180ecdfb3: and rsi, r8
    rsi = t26;

    // 0x180ecdfba: add r11d, dword ptr [rbp - 0xa0]
    r11 = t27;

    // 0x180ecdfc8: seta r10b
    r10 = t28;

    // 0x180ecdfdd: adc r10d, r11d
    r10 = t29;

    // 0x180ecdfe0: shl r10, 0x23
    r10 = t30;

    // 0x180ecdfe4: sub rsi, r13
    rsi = t31;

    // 0x180ecdfe7: add rsi, r10
    rsi = t32;

    // 0x180ece043: mov rax, qword ptr [rbp - 0xb8]
    rax = v2831;

    // 0x180ece07b: mov r13, r12
    r13 = v4314;

    // 0x180ece07e: mov r8, r12
    r8 = v4314;

    // 0x180ece081: xor r8, r15
    r8 = t33;

    // 0x180ece084: imul r8, r15
    r8 = t34;

    // 0x180ece088: mov rcx, r8
    rcx = v4618;

    // 0x180ece08b: shr rcx, 0x3c
    rcx = t35;

    // 0x180ece08f: mov rdx, r8
    rdx = v4618;

    // 0x180ece092: shr rdx, 0x20
    rdx = t36;

    // 0x180ece096: shr rdx, cl
    rdx = t37;

    // 0x180ece099: xor rdx, r8
    rdx = t38;

    // 0x180ece0a6: xor r12, r8
    r12 = t39;

    // 0x180ece0a9: imul r12, r8
    r12 = t40;

    // 0x180ece0ad: mov rcx, r12
    rcx = v4663;

    // 0x180ece0b0: shr rcx, 0x3c
    rcx = t41;

    // 0x180ece0b4: mov r9, r12
    r9 = v4663;

    // 0x180ece0b7: shr r9, 0x20
    r9 = t42;

    // 0x180ece0bb: shr r9, cl
    r9 = t43;

    // 0x180ece0be: imul rdx, r15
    rdx = t44;

    // 0x180ece0c2: xor r9, r12
    r9 = t45;

    // 0x180ece0c5: imul r9, r8
    r9 = t46;

    // 0x180ece0c9: xor rdx, r9
    rdx = t47;

    // 0x180ece0d6: mov r15, r13
    r15 = v4607;

    // 0x180ece0d9: xor r15, r8
    r15 = t48;

    // 0x180ece0dc: imul r15, r8
    r15 = t49;

    // 0x180ece0e0: mov rcx, r15
    rcx = v4725;

    // 0x180ece0e3: shr rcx, 0x3c
    rcx = t50;

    // 0x180ece0e7: mov r12, r15
    r12 = v4725;

    // 0x180ece0ea: shr r12, 0x20
    r12 = t51;

    // 0x180ece0ee: shr r12, cl
    r12 = t52;

    // 0x180ece0fb: xor rcx, rdx
    rcx = t53;

    // 0x180ece0fe: xor r12, r15
    r12 = t54;

    // 0x180ece101: imul r12, r8
    r12 = t55;

    // 0x180ece109: xor r12, r9
    r12 = t56;

    // 0x180ece116: xor r8, r12
    r8 = t57;

    // 0x180ece119: mov r10, r11
    r10 = v4568;

    // 0x180ece129: or r8, rcx
    r8 = t58;

    // 0x180ece133: sete r12b
    r12 = t59;

    // 0x180ece141: xor r13, r8
    r13 = t60;

    // 0x180ece144: imul r13, r8
    r13 = t61;

    // 0x180ece148: mov rcx, r13
    rcx = v4849;

    // 0x180ece14b: shr rcx, 0x3c
    rcx = t62;

    // 0x180ece14f: mov r15, r13
    r15 = v4849;

    // 0x180ece152: shr r15, 0x20
    r15 = t63;

    // 0x180ece156: shr r15, cl
    r15 = t64;

    // 0x180ece15d: xor r15, r13
    r15 = t65;

    // 0x180ece160: imul r15, r8
    r15 = t66;

    // 0x180ece164: xor r15, r9
    r15 = t67;

    // 0x180ece171: xor rcx, r15
    rcx = t68;

    // 0x180ece180: sete cl
    rcx = t69;

    // 0x180ece183: and ecx, r12d
    rcx = t70;

    // 0x180ece186: imul r14, rcx
    r14 = t71;

    // 0x180ece18a: mov rsi, rcx
    rsi = v4925;

    // 0x180ece18d: add r14, r10
    r14 = t72;

    // 0x180ece190: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3251;

    // 0x180ece198: mov r15, rdx
    r15 = v4803;

    // 0x180ece1a0: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4119;

    // 0x180ece1a7: mov r12, r8
    r12 = v4956;

    // 0x180ece1b7: mov r13, qword ptr [rbp - 0x10]
    r13 = v2902;

    // 0x180ece1ce: imul rdi, rsi
    rdi = t73;

    // 0x180ece1d2: add rdi, r10
    rdi = t74;

    // 0x180ece1fa: imul rax, rsi
    rax = t75;

    // 0x180ece1fe: mov rdx, rsi
    rdx = v4936;

    // 0x180ece209: add rax, r10
    rax = t76;

    // 0x180ece220: mov rsi, r13
    rsi = v4970;

    // 0x180ece236: imul rcx, rdx
    rcx = t77;

    // 0x180ece23a: add rcx, r10
    rcx = t78;

    // 0x180ece241: mov r13, rbx
    r13 = v4946;

    // 0x180ece257: mov r10, rsi
    r10 = v5103;

    // 0x180ece25a: mov r15, qword ptr [rbp - 0x70]
    r15 = v3769;

    // 0x180ece25e: mov rcx, r15
    rcx = v5178;

    // 0x180ece271: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3220;

    // 0x180ece288: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4048;

    // 0x180ece28c: imul rdi, rsi
    rdi = v5192;

    // 0x180ece2bd: mov r11, r8
    r11 = v4956;

    // 0x180ece2c0: mov r8, qword ptr [rbp - 0x48]
    r8 = v3039;

    // 0x180ece2c4: sub r8, r11
    r8 = t79;

    // 0x180ece2c7: mov rcx, r8
    rcx = v5274;

    // 0x180ece2ca: mov r14, r8
    r14 = v5274;

    // 0x180ece2cd: sub rcx, rax
    rcx = t80;

    // 0x180ece2da: add r8, rcx
    r8 = t81;

    // 0x180ece2f1: add rcx, r8
    rcx = v5314;

    // 0x180ece315: imul rcx, rsi
    rcx = v5364;

    // 0x180ece32c: mov rdx, r12
    rdx = v4960;

    // 0x180ece333: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4936;

    // 0x180ece337: imul rdi, rsi
    rdi = t82;

    // 0x180ece33b: mov rax, qword ptr [rbp - 0x68]
    rax = v4805;

    // 0x180ece33f: add rdi, rax
    rdi = t83;

    // 0x180ece342: imul rdx, rsi
    rdx = t84;

    // 0x180ece346: add rdx, rax
    rdx = t85;

    // 0x180ece349: mov r12, qword ptr [rbp - 0x88]
    r12 = v2904;

    // 0x180ece354: sub rdi, r9
    rdi = v5420;

    // 0x180ece35e: add r9, rax
    r9 = v5454;

    // 0x180ece369: add rax, r8
    rax = v5454;

    // 0x180ece370: sub rdx, r8
    rdx = v5432;

    // 0x180ece373: mov rsi, rdx
    rsi = v5498;

    // 0x180ece383: sub r14, rax
    r14 = t86;

    // 0x180ece390: add rdx, r14
    rdx = t87;

    // 0x180ece3a3: mov r10, rcx
    r10 = v5545;

    // 0x180ece3b4: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3643;

    // 0x180ece3bb: mov r9, r11
    r9 = v5561;

    // 0x180ece3be: xor r9, r8
    r9 = v5559;

    // 0x180ece3c5: mov rcx, r9
    rcx = v5572;

    // 0x180ece3cc: mov rax, r9
    rax = v5572;

    // 0x180ece3d6: add r10, rdx
    r10 = v5553;

    // 0x180ece3ee: mov r8, r11
    r8 = v5561;

    // 0x180ece3f1: mov r14, r11
    r14 = v5561;

    // 0x180ece3f4: xor r8, rdx
    r8 = v5631;

    // 0x180ece3fb: mov rcx, r8
    rcx = v5644;

    // 0x180ece402: mov r9, r8
    r9 = v5644;

    // 0x180ece42d: xor r11, r9
    r11 = v5701;

    // 0x180ece434: mov rcx, r11
    rcx = v5710;

    // 0x180ece43b: mov r8, r11
    r8 = v5710;

    // 0x180ece459: mov r11, r14
    r11 = v5635;

    // 0x180ece45c: mov r15, r14
    r15 = v5635;

    // 0x180ece45f: xor r11, r9
    r11 = v5757;

    // 0x180ece466: mov rcx, r11
    rcx = v5770;

    // 0x180ece46d: mov r14, r11
    r14 = v5770;

    // 0x180ece4be: mov r11, r15
    r11 = v5761;

    // 0x180ece4c1: mov rsi, r15
    rsi = v5761;

    // 0x180ece4c4: xor r11, r9
    r11 = v5870;

    // 0x180ece4cb: mov rcx, r11
    rcx = v5883;

    // 0x180ece4d2: mov r14, r11
    r14 = v5883;

    // 0x180ece4fe: mov r15, rax
    r15 = v5944;

    // 0x180ece50f: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2805;

    // 0x180ece513: mov r9, rbx
    r9 = v5966;

    // 0x180ece516: xor r9, r8
    r9 = t88;

    // 0x180ece519: imul r9, r8
    r9 = t89;

    // 0x180ece51d: mov rcx, r9
    rcx = v5977;

    // 0x180ece520: shr rcx, 0x3c
    rcx = t90;

    // 0x180ece524: mov rax, r9
    rax = v5977;

    // 0x180ece527: shr rax, 0x20
    rax = t91;

    // 0x180ece52b: shr rax, cl
    rax = t92;

    // 0x180ece52e: xor rax, r9
    rax = t93;

    // 0x180ece53b: mov r14, rbx
    r14 = v5966;

    // 0x180ece53e: xor r14, r11
    r14 = t94;

    // 0x180ece541: imul r14, r11
    r14 = t95;

    // 0x180ece545: mov rcx, r14
    rcx = v6024;

    // 0x180ece548: shr rcx, 0x3c
    rcx = t96;

    // 0x180ece54c: mov r9, r14
    r9 = v6024;

    // 0x180ece54f: shr r9, 0x20
    r9 = t97;

    // 0x180ece553: shr r9, cl
    r9 = t98;

    // 0x180ece556: imul rax, r8
    rax = t99;

    // 0x180ece55a: xor r9, r14
    r9 = t100;

    // 0x180ece55d: imul r9, r11
    r9 = t101;

    // 0x180ece561: xor r9, rax
    r9 = t102;

    // 0x180ece56e: mov r11, rbx
    r11 = v5966;

    // 0x180ece571: xor r11, r8
    r11 = t103;

    // 0x180ece574: imul r11, r8
    r11 = t104;

    // 0x180ece578: mov rcx, r11
    rcx = v6086;

    // 0x180ece57b: shr rcx, 0x3c
    rcx = t105;

    // 0x180ece57f: mov r14, r11
    r14 = v6086;

    // 0x180ece582: shr r14, 0x20
    r14 = t106;

    // 0x180ece586: shr r14, cl
    r14 = t107;

    // 0x180ece593: xor rcx, r9
    rcx = t108;

    // 0x180ece596: xor r14, r11
    r14 = t109;

    // 0x180ece599: imul r14, r8
    r14 = t110;

    // 0x180ece59d: xor r14, rax
    r14 = t111;

    // 0x180ece5aa: xor r8, r14
    r8 = t112;

    // 0x180ece5ad: or r8, rcx
    r8 = t113;

    // 0x180ece5b0: mov r10, r8
    r10 = v6151;

    // 0x180ece5c4: mov r11, rbx
    r11 = v5966;

    // 0x180ece5c7: xor r11, r8
    r11 = t114;

    // 0x180ece5ca: imul r11, r8
    r11 = t115;

    // 0x180ece5ce: mov rcx, r11
    rcx = v6182;

    // 0x180ece5d1: shr rcx, 0x3c
    rcx = t116;

    // 0x180ece5d5: mov r9, r11
    r9 = v6182;

    // 0x180ece5d8: shr r9, 0x20
    r9 = t117;

    // 0x180ece5dc: shr r9, cl
    r9 = t118;

    // 0x180ece5df: xor r9, r11
    r9 = t119;

    // 0x180ece5e2: imul r9, r8
    r9 = t120;

    // 0x180ece5e6: xor r9, rax
    r9 = t121;

    // 0x180ece5ed: mov rax, qword ptr [rbp - 0x10]
    rax = v2902;

    // 0x180ece5fb: mov r11, rax
    r11 = v6233;

    // 0x180ece60f: sub r15, rdx
    r15 = v6270;

    // 0x180ece622: xor rax, r9
    rax = t122;

    // 0x180ece625: sete cl
    rcx = t123;

    // 0x180ece62e: or rax, r10
    rax = t124;

    // 0x180ece636: setne al
    rax = t125;

    // 0x180ece642: mov r10, rax
    r10 = v6327;

    // 0x180ece64f: xor rsi, rax
    rsi = v6336;

    // 0x180ece656: mov rcx, rsi
    rcx = v6345;

    // 0x180ece65d: mov r9, rsi
    r9 = v6345;

    // 0x180ece681: add r15, rdx
    r15 = v6229;

    // 0x180ece684: mov rax, r9
    rax = v6403;

    // 0x180ece687: sub rax, r15
    rax = v6429;

    // 0x180ece694: mov r9, qword ptr [rbp - 0x38]
    r9 = v3257;

    // 0x180ece698: xor r9, r8
    r9 = t126;

    // 0x180ece69b: imul r9, r8
    r9 = t127;

    // 0x180ece69f: mov rcx, r9
    rcx = v6450;

    // 0x180ece6a2: shr rcx, 0x3c
    rcx = t128;

    // 0x180ece6a6: mov r14, r9
    r14 = v6450;

    // 0x180ece6a9: shr r14, 0x20
    r14 = t129;

    // 0x180ece6ad: shr r14, cl
    r14 = t130;

    // 0x180ece6cb: sub rax, r15
    rax = v6493;

    // 0x180ece6ce: sub rax, rdx
    rax = v6495;

    // 0x180ece6d1: xor r14, r9
    r14 = t131;

    // 0x180ece6d4: imul r14, r8
    r14 = t132;

    // 0x180ece6d8: xor r14, qword ptr [rbp - 0x80]
    r14 = t133;

    // 0x180ece6e3: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3251;

    // 0x180ece6f7: mov r8, r14
    r8 = v6522;

    // 0x180ece6fa: sub r8, r15
    r8 = v6568;

    // 0x180ece6fd: sub r8, rdx
    r8 = v6570;

    // 0x180ece700: sub r8, rax
    r8 = v6578;

    // 0x180ece70d: mov r12, qword ptr [rbp - 0x60]
    r12 = v3067;

    // 0x180ece711: mov r13, r12
    r13 = v6596;

    // 0x180ece714: xor r13, r14
    r13 = t134;

    // 0x180ece717: imul r13, r14
    r13 = t135;

    // 0x180ece71b: mov rcx, r13
    rcx = v6607;

    // 0x180ece71e: shr rcx, 0x3c
    rcx = t136;

    // 0x180ece722: mov r10, r13
    r10 = v6607;

    // 0x180ece725: shr r10, 0x20
    r10 = t137;

    // 0x180ece729: shr r10, cl
    r10 = t138;

    // 0x180ece736: add r9, r8
    r9 = t139;

    // 0x180ece739: xor r10, r13
    r10 = t140;

    // 0x180ece73c: imul r10, r14
    r10 = t141;

    // 0x180ece74a: mov r14, r12
    r14 = v6596;

    // 0x180ece74d: xor r14, r8
    r14 = t142;

    // 0x180ece750: imul r14, r8
    r14 = t143;

    // 0x180ece754: mov rcx, r14
    rcx = v6668;

    // 0x180ece757: shr rcx, 0x3c
    rcx = t144;

    // 0x180ece75b: mov r13, r14
    r13 = v6668;

    // 0x180ece75e: shr r13, 0x20
    r13 = t145;

    // 0x180ece762: shr r13, cl
    r13 = t146;

    // 0x180ece765: xor r13, r14
    r13 = t147;

    // 0x180ece768: imul r13, r8
    r13 = t148;

    // 0x180ece76c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4936;

    // 0x180ece77a: xor r13, r10
    r13 = t149;

    // 0x180ece78a: sete r11b
    r11 = t150;

    // 0x180ece79c: mov rsi, r12
    rsi = v6596;

    // 0x180ece79f: mov r14, r12
    r14 = v6596;

    // 0x180ece7a2: xor r14, r8
    r14 = t151;

    // 0x180ece7a5: imul r14, r8
    r14 = t152;

    // 0x180ece7a9: mov rcx, r14
    rcx = v6768;

    // 0x180ece7ac: shr rcx, 0x3c
    rcx = t153;

    // 0x180ece7b0: mov r13, r14
    r13 = v6768;

    // 0x180ece7b3: shr r13, 0x20
    r13 = t154;

    // 0x180ece7b7: shr r13, cl
    r13 = t155;

    // 0x180ece7ba: xor r13, r14
    r13 = t156;

    // 0x180ece7bd: imul r13, r8
    r13 = t157;

    // 0x180ece7c1: xor r13, r10
    r13 = t158;

    // 0x180ece7d1: sete bl
    rbx = t159;

    // 0x180ece7e4: mov r14, r12
    r14 = v6596;

    // 0x180ece7e7: xor r14, r8
    r14 = t160;

    // 0x180ece7ea: imul r14, r8
    r14 = t161;

    // 0x180ece7ee: mov rcx, r14
    rcx = v6842;

    // 0x180ece7f1: shr rcx, 0x3c
    rcx = t162;

    // 0x180ece7f5: mov r13, r14
    r13 = v6842;

    // 0x180ece7f8: shr r13, 0x20
    r13 = t163;

    // 0x180ece7fc: shr r13, cl
    r13 = t164;

    // 0x180ece7ff: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5326;

    // 0x180ece803: mov r12, qword ptr [rbp - 0x70]
    r12 = v5456;

    // 0x180ece80b: xor r13, r14
    r13 = t165;

    // 0x180ece80e: imul r13, r8
    r13 = t166;

    // 0x180ece812: xor r13, r10
    r13 = t167;

    // 0x180ece822: sete r13b
    r13 = t168;

    // 0x180ece834: mov r8, rsi
    r8 = v6757;

    // 0x180ece837: xor r8, rdi
    r8 = t169;

    // 0x180ece83a: imul r8, rdi
    r8 = t170;

    // 0x180ece83e: mov rcx, r8
    rcx = v6931;

    // 0x180ece841: shr rcx, 0x3c
    rcx = t171;

    // 0x180ece845: mov r14, r8
    r14 = v6931;

    // 0x180ece848: shr r14, 0x20
    r14 = t172;

    // 0x180ece84c: shr r14, cl
    r14 = t173;

    // 0x180ece84f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5479;

    // 0x180ece853: mov r12, qword ptr [rbp - 0x68]
    r12 = v5601;

    // 0x180ece857: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5839;

    // 0x180ece862: xor r14, r8
    r14 = t174;

    // 0x180ece865: imul r14, rdi
    r14 = t175;

    // 0x180ece869: xor r14, r10
    r14 = t176;

    // 0x180ece86c: sub r14, r15
    r14 = v6988;

    // 0x180ece86f: sub r14, rdx
    r14 = v6995;

    // 0x180ece872: sub r14, rax
    r14 = v7003;

    // 0x180ece875: sub r14, r9
    r14 = v7011;

    // 0x180ece882: add rcx, r14
    rcx = t177;

    // 0x180ece885: add r15, qword ptr [rbp - 0xf8]
    r15 = v2792;

    // 0x180ece88c: add r15, rdx
    r15 = v7037;

    // 0x180ece88f: add r15, rax
    r15 = v7045;

    // 0x180ece892: add r15, r9
    r15 = v7053;

    // 0x180ece895: and bl, r11b
    rbx = t178;

    // 0x180ece898: and bl, r13b
    rbx = t179;

    // 0x180ece89b: movzx eax, bl
    rax = t180;

    // 0x180ece8a5: mov rsi, rax
    rsi = v7087;

    // 0x180ece8a8: add r15, rcx
    r15 = v7061;

    // 0x180ece8b5: mov r12, qword ptr [rbp - 0x10]
    r12 = v2902;

    // 0x180ece8bc: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2818;

    // 0x180ece8c3: sub rcx, rax
    rcx = t181;

    // 0x180ece8d0: add rdx, rcx
    rdx = t182;

    // 0x180ece8e0: mov rdi, rcx
    rdi = v7141;

    // 0x180ece8e3: mov r14, rsi
    r14 = v7098;

    // 0x180ece8e6: mov rcx, rsi
    rcx = v7098;

    // 0x180ece8ed: mov r11, qword ptr [rbp - 0x30]
    r11 = v6551;

    // 0x180ece8f1: or r14, r11
    r14 = v7166;

    // 0x180ece8f8: mov r13, qword ptr [rbp - 0x18]
    r13 = v6710;

    // 0x180ece8fc: or r14, r13
    r14 = v7186;

    // 0x180ece8ff: mov rax, r14
    rax = v7188;

    // 0x180ece902: mov r10, qword ptr [rbp - 0x48]
    r10 = v6252;

    // 0x180ece906: or rax, r10
    rax = v7197;

    // 0x180ece909: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5944;

    // 0x180ece90d: or rax, rsi
    rax = v7206;

    // 0x180ece910: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6374;

    // 0x180ece914: or rax, rbx
    rax = v7215;

    // 0x180ece91b: add rdi, rdx
    rdi = v7149;

    // 0x180ece939: mov r8, qword ptr [rbp - 0x128]
    r8 = v3011;

    // 0x180ece940: sub r8, rdx
    r8 = t183;

    // 0x180ece94d: add rdi, r8
    rdi = t184;

    // 0x180ece950: or rsi, r10
    rsi = v7197;

    // 0x180ece953: or rsi, rbx
    rsi = v7215;

    // 0x180ece95a: sub r8, rsi
    r8 = v7266;

    // 0x180ece967: add rdi, r8
    rdi = t185;

    // 0x180ece977: mov r9, qword ptr [rbp - 0x38]
    r9 = v3257;

    // 0x180ece97b: sub r9, rdx
    r9 = t186;

    // 0x180ece97e: add r9, r8
    r9 = t187;

    // 0x180ece981: add rdx, rsi
    rdx = v7256;

    // 0x180ece984: sub r9, rsi
    r9 = v7339;

    // 0x180ece98b: add rdx, rdi
    rdx = v7347;

    // 0x180ece98e: sub r9, rdi
    r9 = v7355;

    // 0x180ece9a2: sub r9, rsi
    r9 = v7375;

    // 0x180ece9af: add rdi, r9
    rdi = t188;

    // 0x180ece9b2: add rsi, rdx
    rsi = v7367;

    // 0x180ece9c6: add rdx, rdi
    rdx = v7425;

    // 0x180ece9cd: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3026;

    // 0x180ece9d4: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3186;

    // 0x180ece9db: sub rcx, rsi
    rcx = v7456;

    // 0x180ece9e2: add rcx, rsi
    rcx = v7458;

    // 0x180ece9f5: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2872;

    // 0x180ecea09: sete sil
    rsi = t189;

    // 0x180ecea0d: mov ecx, dword ptr [rbp - 0xc4]
    rcx = t190;

    // 0x180ecea13: and ecx, esi
    rcx = t191;

    // 0x180ecea15: or ecx, edi
    rcx = t192;

    // 0x180ecea1d: or esi, ecx
    rsi = t192;

    // 0x180ecea2d: or r8d, esi
    r8 = t192;

    // 0x180ecea34: and r11d, r8d
    r11 = t193;

    // 0x180ecea41: imul r13, qword ptr [rbp - 0x138]
    r13 = t194;

    // 0x180ecea49: and r11d, 1
    r11 = t195;

    // 0x180ecea4d: or r11, r14
    r11 = v7589;

    // 0x180ecea50: imul r13, r11
    r13 = t196;

    // 0x180ecea54: add r13, qword ptr [rbp - 0x130]
    r13 = t197;

    // 0x180ecea68: mov r8, qword ptr [rbp - 0x60]
    r8 = v3067;

    // 0x180ecea6c: sub r8, rdx
    r8 = t198;

    // 0x180ecea79: add rsi, r8
    rsi = t199;

    // 0x180ecea8d: add rax, rsi
    rax = v7650;

    // 0x180ecea9e: imul rax, r11
    rax = t200;

    // 0x180eceaac: add rcx, rax
    rcx = t201;

    // 0x180eceaaf: imul rcx, qword ptr [rbp - 0xb0]
    rcx = t202;

    // 0x180eceacb: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3093;

    // 0x180eceae6: mov r9, r10
    r9 = v7197;

    // 0x180eceaf7: sub r10, rdx
    r10 = v7745;

    // 0x180eceafa: mov r8, qword ptr [rbp - 0x28]
    r8 = v6374;

    // 0x180eceb02: add r10, rdx
    r10 = v7737;

    // 0x180eceb05: add rsi, r10
    rsi = v7717;

    // 0x180eceb0f: add r10, rsi
    r10 = v7771;

    // 0x180eceb12: or rbx, rdi
    rbx = v7502;

    // 0x180eceb15: or rbx, qword ptr [rbp - 0x20]
    rbx = v7799;

    // 0x180eceb19: mov rax, qword ptr [rbp - 0x148]
    rax = v3106;

    // 0x180eceb20: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3643;

    // 0x180eceb27: sub rax, rcx
    rax = v7813;

    // 0x180eceb2a: mov r14, qword ptr [rbp - 0x18]
    r14 = v6710;

    // 0x180eceb2e: or rbx, r14
    rbx = v7806;

    // 0x180eceb31: or rbx, r8
    rbx = v7827;

    // 0x180eceb34: mov rsi, r8
    rsi = v7757;

    // 0x180eceb37: imul rbx, rax
    rbx = v7817;

    // 0x180eceb45: imul rax, r11
    rax = t203;

    // 0x180eceb53: add r12, rax
    r12 = t204;

    // 0x180eceb56: imul r12, qword ptr [rbp - 0x158]
    r12 = t205;

    // 0x180eceb68: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3132;

    // 0x180eceb73: mov rax, rcx
    rax = v7815;

    // 0x180eceb76: sub rdi, rcx
    rdi = v7869;

    // 0x180eceb90: add rbx, rax
    rbx = v7843;

    // 0x180eceb93: add rdi, rax
    rdi = v7875;

    // 0x180eceb96: sub rcx, rdi
    rcx = v7891;

    // 0x180ecebb0: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2902;

    // 0x180ecebbb: sub r8, rdi
    r8 = v7871;

    // 0x180ecebbe: sub r8, rdx
    r8 = v7944;

    // 0x180ecebcb: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4432;

    // 0x180ecebe3: sub rcx, rdi
    rcx = v7990;

    // 0x180ecebe6: sub rcx, rdx
    rcx = v7994;

    // 0x180ecebe9: sub rcx, r8
    rcx = v8002;

    // 0x180ecebf1: sub rax, rdi
    rax = v7933;

    // 0x180ecebf4: sub rax, rdx
    rax = v8022;

    // 0x180ecebf7: sub rax, r8
    rax = v8030;

    // 0x180ecebfa: sub rax, rcx
    rax = v8038;

    // 0x180ecec0a: sub r9, rdi
    r9 = v7981;

    // 0x180ecec0d: sub r9, rdx
    r9 = v8064;

    // 0x180ecec10: add rdx, rdi
    rdx = v7903;

    // 0x180ecec13: mov rax, r9
    rax = v8072;

    // 0x180ecec16: sub rax, r8
    rax = v8088;

    // 0x180ecec19: add rdx, r8
    rdx = v7960;

    // 0x180ecec1c: sub rax, rcx
    rax = v8090;

    // 0x180ecec1f: add rdx, rcx
    rdx = v8018;

    // 0x180ecec26: sub rax, rsi
    rax = v8106;

    // 0x180ecec29: add rdx, rsi
    rdx = v8122;

    // 0x180ecec31: add rdx, rax
    rdx = v8142;

    // 0x180ecec3e: imul rax, r11
    rax = t206;

    // 0x180ecec4c: add rcx, rax
    rcx = t207;

    // 0x180ecec4f: imul rcx, qword ptr [rbp - 0x160]
    rcx = t208;

    // 0x180ecec61: mov r11, qword ptr [rbp - 0x168]
    r11 = v3171;

    // 0x180ecec70: mov rax, qword ptr [rbp - 0x170]
    rax = v3158;

    // 0x180ecec7a: mov sil, byte ptr [rbp - 0x78]
    rsi = t209;

    // 0x180ecec7e: and sil, byte ptr [rbp - 0x80]
    rsi = t210;

    // 0x180ecec82: and sil, byte ptr [rbp - 0x88]
    rsi = t211;

    // 0x180ecec89: movzx r8d, sil
    r8 = t212;

    // 0x180ecec91: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4902;

    // 0x180ecec98: or rsi, qword ptr [rbp - 0x118]
    rsi = t213;

    // 0x180ececb5: mov r9, qword ptr [rbp - 0x150]
    r9 = v2673;

    // 0x180ececbf: mov r15, qword ptr [rbp - 0xa8]
    r15 = v7228;

    // 0x180ececca: mov r15, qword ptr [rbp - 0x38]
    r15 = v7437;

    // 0x180ececd2: mov r15, qword ptr [rbp - 0xc0]
    r15 = v7472;

    // 0x180ecece7: mov r15, qword ptr [rbp - 0x60]
    r15 = v7658;

    // 0x180ececf2: mov r15, qword ptr [rbp - 0xb0]
    r15 = v7693;

    // 0x180eced23: setne cl
    rcx = t214;

    // 0x180eced26: or cl, byte ptr [rbp - 2]
    rcx = t215;

    // 0x180eced29: movzx ecx, cl
    rcx = t216;

    // 0x180eced2c: or rcx, r8
    rcx = v8406;

    // 0x180eced2f: imul rax, rcx
    rax = t217;

    // 0x180eced33: imul rcx, r11
    rcx = t218;

    // 0x180eced37: add rcx, r14
    rcx = t219;

    // 0x180eced3a: adc rax, rdi
    rax = t220;

    // 0x180eced5c: mov r11, qword ptr [rbp - 0x28]
    r11 = v6374;

    // 0x180eced6e: sub rcx, rax
    rcx = v8477;

    // 0x180eced71: mov r10, qword ptr [rbp - 0x30]
    r10 = v6551;

    // 0x180eced79: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6522;

    // 0x180eced80: sub rdx, rax
    rdx = v8493;

    // 0x180eced83: sub rdx, rcx
    rdx = v8495;

    // 0x180eced86: mov rdi, rdx
    rdi = v8503;

    // 0x180eced93: add rdx, rdi
    rdx = t221;

    // 0x180eced96: add rax, qword ptr [rbp - 0xf8]
    rax = v2792;

    // 0x180eced9d: add rax, rcx
    rax = v8523;

    // 0x180ecedad: mov r8, qword ptr [rbp - 0x18]
    r8 = v6710;

    // 0x180ecedb5: add rcx, rdx
    rcx = v8541;

    // 0x180ecedc9: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6252;

    // 0x180ecedf0: add rcx, rdi
    rcx = v8596;

    // 0x180ecedf7: sub rdi, rcx
    rdi = v8592;

    // 0x180ecedfa: add rsi, rdi
    rsi = v8236;

    // 0x180ecee01: sub rdi, rsi
    rdi = v8610;

    // 0x180ecee0e: add rdx, rdi
    rdx = v8638;

    // 0x180ecee15: sub rdi, rdx
    rdi = v8630;

    // 0x180ecee18: mov r8, rdi
    r8 = v8652;

    // 0x180ecee25: add rdi, r8
    rdi = v8662;

    // 0x180ecee2d: add rax, qword ptr [rbp - 0xb8]
    rax = v2831;

    // 0x180ecee34: add rax, rcx
    rax = v8676;

    // 0x180ecee37: add rax, rsi
    rax = v8684;

    // 0x180ecee3a: add rax, rdx
    rax = v8692;

    // 0x180ecee3d: add rax, rdi
    rax = v8700;

    // 0x180ecee51: mov r12, r9
    r12 = v8251;

    // 0x180ecee5b: pop rbp
    rbp = v2057;

    // 0x1803e32fc: mov rsp, r12
    rsp = v8734;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8264;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8277;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8290;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7607;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8314;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8327;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7791;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7895;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7863;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8146;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8170;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t222;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803e330c: call qword ptr [rax + 0x110]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t223;
    *(uint8_t*)0x7fff001fee4e = t224;
    *(uint8_t*)0x7fff001fee4d = t225;
    *(uint8_t*)0x7fff001fee4c = t226;
    *(uint8_t*)0x7fff001fee4b = t227;
    *(uint8_t*)0x7fff001fee4a = t228;
    *(uint8_t*)0x7fff001fee49 = t229;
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
    *(uint8_t*)0x7fff001fee7f = t230;
    *(uint8_t*)0x7fff001fee7e = t231;
    *(uint8_t*)0x7fff001fee7d = t232;
    *(uint8_t*)0x7fff001fee7c = t233;
    *(uint8_t*)0x7fff001fee7b = t234;
    *(uint8_t*)0x7fff001fee7a = t235;
    *(uint8_t*)0x7fff001fee79 = t236;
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
    *(uint8_t*)0x7fff001fee27 = t237;
    *(uint8_t*)0x7fff001fee26 = t238;
    *(uint8_t*)0x7fff001fee25 = t239;
    *(uint8_t*)0x7fff001fee24 = t240;
    *(uint8_t*)0x7fff001fee23 = t241;
    *(uint8_t*)0x7fff001fee22 = t242;
    *(uint8_t*)0x7fff001fee21 = t243;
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
    *(uint8_t*)0x7fff001feebf = t244;
    *(uint8_t*)0x7fff001feebe = t245;
    *(uint8_t*)0x7fff001feebd = t246;
    *(uint8_t*)0x7fff001feebc = t247;
    *(uint8_t*)0x7fff001feebb = t248;
    *(uint8_t*)0x7fff001feeba = t249;
    *(uint8_t*)0x7fff001feeb9 = t250;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t251;
    *(uint8_t*)0x7fff001feec6 = t252;
    *(uint8_t*)0x7fff001feec5 = t253;
    *(uint8_t*)0x7fff001feec4 = t254;
    *(uint8_t*)0x7fff001feec3 = t255;
    *(uint8_t*)0x7fff001feec2 = t256;
    *(uint8_t*)0x7fff001feec1 = t257;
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
    *(uint8_t*)0x7fff001feee7 = t258;
    *(uint8_t*)0x7fff001feee6 = t259;
    *(uint8_t*)0x7fff001feee5 = t260;
    *(uint8_t*)0x7fff001feee4 = t261;
    *(uint8_t*)0x7fff001feee3 = t262;
    *(uint8_t*)0x7fff001feee2 = t263;
    *(uint8_t*)0x7fff001feee1 = t264;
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
    *(uint8_t*)0x7fff001feeff = t265;
    *(uint8_t*)0x7fff001feefe = t266;
    *(uint8_t*)0x7fff001feefd = t267;
    *(uint8_t*)0x7fff001feefc = t268;
    *(uint8_t*)0x7fff001feefb = t269;
    *(uint8_t*)0x7fff001feefa = t270;
    *(uint8_t*)0x7fff001feef9 = t271;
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
    *(uint8_t*)0x7fff001fef0f = t272;
    *(uint8_t*)0x7fff001fef0e = t273;
    *(uint8_t*)0x7fff001fef0d = t274;
    *(uint8_t*)0x7fff001fef0c = t275;
    *(uint8_t*)0x7fff001fef0b = t276;
    *(uint8_t*)0x7fff001fef0a = t277;
    *(uint8_t*)0x7fff001fef09 = t278;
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
    *(uint8_t*)0x7fff001fef37 = t279;
    *(uint8_t*)0x7fff001fef36 = t280;
    *(uint8_t*)0x7fff001fef35 = t281;
    *(uint8_t*)0x7fff001fef34 = t282;
    *(uint8_t*)0x7fff001fef33 = t283;
    *(uint8_t*)0x7fff001fef32 = t284;
    *(uint8_t*)0x7fff001fef31 = t285;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t286;
    *(uint8_t*)0x7fff001fef66 = t287;
    *(uint8_t*)0x7fff001fef65 = t288;
    *(uint8_t*)0x7fff001fef64 = t289;
    *(uint8_t*)0x7fff001fef63 = t290;
    *(uint8_t*)0x7fff001fef62 = t291;
    *(uint8_t*)0x7fff001fef61 = t292;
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
    *(uint8_t*)0x7fff001fef7f = t293;
    *(uint8_t*)0x7fff001fef7e = t294;
    *(uint8_t*)0x7fff001fef7d = t295;
    *(uint8_t*)0x7fff001fef7c = t296;
    *(uint8_t*)0x7fff001fef7b = t297;
    *(uint8_t*)0x7fff001fef7a = t298;
    *(uint8_t*)0x7fff001fef79 = t299;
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
    *(uint8_t*)0x7fff001fefbf = t300;
    *(uint8_t*)0x7fff001fefbe = t301;
    *(uint8_t*)0x7fff001fefbd = t302;
    *(uint8_t*)0x7fff001fefbc = t303;
    *(uint8_t*)0x7fff001fefbb = t304;
    *(uint8_t*)0x7fff001fefba = t305;
    *(uint8_t*)0x7fff001fefb9 = t306;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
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

    // 0x1803f04a1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181350f29: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181350f3a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ecda7a: push rbp
    *(uint8_t*)0x7fff001fee37 = t300;
    *(uint8_t*)0x7fff001fee36 = t301;
    *(uint8_t*)0x7fff001fee35 = t302;
    *(uint8_t*)0x7fff001fee34 = t303;
    *(uint8_t*)0x7fff001fee33 = t304;
    *(uint8_t*)0x7fff001fee32 = t305;
    *(uint8_t*)0x7fff001fee31 = t306;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ecda89: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x1f;
    *(uint8_t*)0x7fff001fed3e = 0xdc;
    *(uint8_t*)0x7fff001fed3d = 0xfa;
    *(uint8_t*)0x7fff001fed3c = 0xe;
    *(uint8_t*)0x7fff001fed3b = 0xff;
    *(uint8_t*)0x7fff001fed3a = 0xc0;
    *(uint8_t*)0x7fff001fed39 = 0x82;
    *(uint64_t*)0x7fff001fed38 = v2792;

    // 0x180ecda95: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t307;
    *(uint8_t*)0x7fff001fee06 = t308;
    *(uint8_t*)0x7fff001fee05 = t309;
    *(uint8_t*)0x7fff001fee04 = t310;
    *(uint8_t*)0x7fff001fee03 = t311;
    *(uint8_t*)0x7fff001fee02 = t312;
    *(uint8_t*)0x7fff001fee01 = t313;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x180ecda9e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t314;
    *(uint8_t*)0x7fff001fed8e = t315;
    *(uint8_t*)0x7fff001fed8d = t316;
    *(uint8_t*)0x7fff001fed8c = t317;
    *(uint8_t*)0x7fff001fed8b = t318;
    *(uint8_t*)0x7fff001fed8a = t319;
    *(uint8_t*)0x7fff001fed89 = t320;
    *(uint64_t*)0x7fff001fed88 = v2818;

    // 0x180ecdaaa: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x7f;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xb6;
    *(uint64_t*)0x7fff001fed78 = v2831;

    // 0x180ecdad2: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xfa021001f71444bd;

    // 0x180ecdad9: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2872;

    // 0x180ecdaed: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xfa021001f71444be;

    // 0x180ecdb18: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2904;

    // 0x180ecdb2f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xde5c4ea4b32fa753;

    // 0x180ecdb32: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180ecdb42: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xde5c4ea4b32fa754;

    // 0x180ecdb48: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2902;

    // 0x180ecdb51: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t321;
    *(uint8_t*)0x7fff001fed0e = t322;
    *(uint8_t*)0x7fff001fed0d = t323;
    *(uint8_t*)0x7fff001fed0c = t324;
    *(uint8_t*)0x7fff001fed0b = t325;
    *(uint8_t*)0x7fff001fed0a = t326;
    *(uint8_t*)0x7fff001fed09 = t327;
    *(uint64_t*)0x7fff001fed08 = v3011;

    // 0x180ecdb64: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t328;
    *(uint8_t*)0x7fff001fed76 = t329;
    *(uint8_t*)0x7fff001fed75 = t330;
    *(uint8_t*)0x7fff001fed74 = t331;
    *(uint8_t*)0x7fff001fed73 = t332;
    *(uint8_t*)0x7fff001fed72 = t333;
    *(uint8_t*)0x7fff001fed71 = t334;
    *(uint64_t*)0x7fff001fed70 = v3026;

    // 0x180ecdb73: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t335;
    *(uint8_t*)0x7fff001fedee = t336;
    *(uint8_t*)0x7fff001feded = t337;
    *(uint8_t*)0x7fff001fedec = t338;
    *(uint8_t*)0x7fff001fedeb = t339;
    *(uint8_t*)0x7fff001fedea = t340;
    *(uint8_t*)0x7fff001fede9 = t341;
    *(uint64_t*)0x7fff001fede8 = v3039;

    // 0x180ecdb7f: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t342;
    *(uint8_t*)0x7fff001fecfe = t343;
    *(uint8_t*)0x7fff001fecfd = t344;
    *(uint8_t*)0x7fff001fecfc = t345;
    *(uint8_t*)0x7fff001fecfb = t346;
    *(uint8_t*)0x7fff001fecfa = t347;
    *(uint8_t*)0x7fff001fecf9 = t348;
    *(uint64_t*)0x7fff001fecf8 = v3052;

    // 0x180ecdb96: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t349;
    *(uint8_t*)0x7fff001fedd6 = t350;
    *(uint8_t*)0x7fff001fedd5 = t351;
    *(uint8_t*)0x7fff001fedd4 = t352;
    *(uint8_t*)0x7fff001fedd3 = t353;
    *(uint8_t*)0x7fff001fedd2 = t354;
    *(uint8_t*)0x7fff001fedd1 = t355;
    *(uint64_t*)0x7fff001fedd0 = v3067;

    // 0x180ecdba2: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t356;
    *(uint8_t*)0x7fff001fed86 = t357;
    *(uint8_t*)0x7fff001fed85 = t358;
    *(uint8_t*)0x7fff001fed84 = t359;
    *(uint8_t*)0x7fff001fed83 = t360;
    *(uint8_t*)0x7fff001fed82 = t361;
    *(uint8_t*)0x7fff001fed81 = t362;
    *(uint64_t*)0x7fff001fed80 = v3080;

    // 0x180ecdbb1: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x60;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v3093;

    // 0x180ecdbc0: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t363;
    *(uint8_t*)0x7fff001fecee = t364;
    *(uint8_t*)0x7fff001feced = t365;
    *(uint8_t*)0x7fff001fecec = t366;
    *(uint8_t*)0x7fff001feceb = t367;
    *(uint8_t*)0x7fff001fecea = t368;
    *(uint8_t*)0x7fff001fece9 = t369;
    *(uint64_t*)0x7fff001fece8 = v3106;

    // 0x180ecdbcf: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t370;
    *(uint8_t*)0x7fff001fecde = t371;
    *(uint8_t*)0x7fff001fecdd = t372;
    *(uint8_t*)0x7fff001fecdc = t373;
    *(uint8_t*)0x7fff001fecdb = t374;
    *(uint8_t*)0x7fff001fecda = t375;
    *(uint8_t*)0x7fff001fecd9 = t376;
    *(uint64_t*)0x7fff001fecd8 = v3119;

    // 0x180ecdbde: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3132;

    // 0x180ecdbed: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t377;
    *(uint8_t*)0x7fff001fecd6 = t378;
    *(uint8_t*)0x7fff001fecd5 = t379;
    *(uint8_t*)0x7fff001fecd4 = t380;
    *(uint8_t*)0x7fff001fecd3 = t381;
    *(uint8_t*)0x7fff001fecd2 = t382;
    *(uint8_t*)0x7fff001fecd1 = t383;
    *(uint64_t*)0x7fff001fecd0 = v3145;

    // 0x180ecdbfc: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3158;

    // 0x180ecdc0b: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3171;

    // 0x180ecdc3a: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3199;

    // 0x180ecdc44: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3220;

    // 0x180ecdc67: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t384;
    *(uint8_t*)0x7fff001fedfe = t385;
    *(uint8_t*)0x7fff001fedfd = t386;
    *(uint8_t*)0x7fff001fedfc = t387;
    *(uint8_t*)0x7fff001fedfb = t388;
    *(uint8_t*)0x7fff001fedfa = t389;
    *(uint8_t*)0x7fff001fedf9 = t390;
    *(uint64_t*)0x7fff001fedf8 = v3257;

    // 0x180ecdc7e: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t391;
    *(uint8_t*)0x7fff001fee1e = t392;
    *(uint8_t*)0x7fff001fee1d = t393;
    *(uint8_t*)0x7fff001fee1c = t394;
    *(uint8_t*)0x7fff001fee1b = t395;
    *(uint8_t*)0x7fff001fee1a = t396;
    *(uint8_t*)0x7fff001fee19 = t397;
    *(uint64_t*)0x7fff001fee18 = v3276;

    // 0x180ecdc9c: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t398;
    *(uint8_t*)0x7fff001fed96 = t399;
    *(uint8_t*)0x7fff001fed95 = t400;
    *(uint8_t*)0x7fff001fed94 = t401;
    *(uint8_t*)0x7fff001fed93 = t402;
    *(uint8_t*)0x7fff001fed92 = t403;
    *(uint8_t*)0x7fff001fed91 = t404;
    *(uint64_t*)0x7fff001fed90 = v3324;

    // 0x180ecdca3: add ecx, r15d
    *(bytes<0>*)<sym> = t405;

    // 0x180ecdca8: cmp r11, rdx
    *(bytes<0>*)<sym> = t406;

    // 0x180ecdcb2: cmp rax, 0x14
    *(bytes<0>*)<sym> = t407;

    // 0x180ecdcb6: adc esi, ecx
    *(bytes<0>*)<sym> = t408;

    // 0x180ecdcf2: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t409;
    *(uint8_t*)0x7fff001fed06 = t410;
    *(uint8_t*)0x7fff001fed05 = t411;
    *(uint8_t*)0x7fff001fed04 = t412;
    *(uint8_t*)0x7fff001fed03 = t413;
    *(uint8_t*)0x7fff001fed02 = t414;
    *(uint8_t*)0x7fff001fed01 = t415;
    *(uint64_t*)0x7fff001fed00 = v3430;

    // 0x180ecdd07: add r11d, ecx
    *(bytes<0>*)<sym> = t416;

    // 0x180ecdd11: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3251;

    // 0x180ecdd17: cmp rdx, rsi
    *(bytes<0>*)<sym> = t417;

    // 0x180ecdd1d: cmp r9, rsi
    *(bytes<0>*)<sym> = t418;

    // 0x180ecdd20: adc ecx, r11d
    *(bytes<0>*)<sym> = t419;

    // 0x180ecdd48: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3186;

    // 0x180ecddb5: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v2673;

    // 0x180ecde03: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ecde09: mov dword ptr [rbp - 0xd0], ecx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x180ecde45: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3692;

    // 0x180ecde57: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ecde5d: mov dword ptr [rbp - 0xcc], ecx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x180ecde90: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x180ecdea9: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ecdeaf: mov dword ptr [rbp - 0xc8], ecx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x180ecdebd: mov dword ptr [rbp - 0x98], ecx
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x180ecdec7: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v3769;

    // 0x180ecded6: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4048;

    // 0x180ecdf2f: mov qword ptr [rcx + rsi], rdx
    *(uint64_t*)0x7fff001fecb0 = v4173;

    // 0x180ecdf5f: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v4119;

    // 0x180ecdf8f: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3643;

    // 0x180ecdfba: add r11d, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t405;

    // 0x180ecdfc4: cmp qword ptr [rbp - 0x18], rax
    *(bytes<0>*)<sym> = t420;

    // 0x180ecdfd6: mov qword ptr [rdi + rcx], rdx
    *(uint64_t*)0x7fff001fecb0 = v4295;

    // 0x180ecdfda: cmp rsi, rax
    *(bytes<0>*)<sym> = t421;

    // 0x180ecdfdd: adc r10d, r11d
    *(bytes<0>*)<sym> = t422;

    // 0x180ecdffc: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4432;

    // 0x180ece02f: cmp dl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ece037: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ece105: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t423;
    *(uint8_t*)0x7fff001fedb6 = t424;
    *(uint8_t*)0x7fff001fedb5 = t425;
    *(uint8_t*)0x7fff001fedb4 = t426;
    *(uint8_t*)0x7fff001fedb3 = t427;
    *(uint8_t*)0x7fff001fedb2 = t428;
    *(uint8_t*)0x7fff001fedb1 = t429;
    *(uint64_t*)0x7fff001fedb0 = v4703;

    // 0x180ece12c: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t430;
    *(uint8_t*)0x7fff001fed1e = t431;
    *(uint8_t*)0x7fff001fed1d = t432;
    *(uint8_t*)0x7fff001fed1c = t433;
    *(uint8_t*)0x7fff001fed1b = t434;
    *(uint8_t*)0x7fff001fed1a = t435;
    *(uint8_t*)0x7fff001fed19 = t436;
    *(uint64_t*)0x7fff001fed18 = v4820;

    // 0x180ece174: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t437;
    *(uint8_t*)0x7fff001fed26 = t438;
    *(uint8_t*)0x7fff001fed25 = t439;
    *(uint8_t*)0x7fff001fed24 = t440;
    *(uint8_t*)0x7fff001fed23 = t441;
    *(uint8_t*)0x7fff001fed22 = t442;
    *(uint8_t*)0x7fff001fed21 = t443;
    *(uint64_t*)0x7fff001fed20 = v4902;

    // 0x180ece183: and ecx, r12d
    *(bytes<0>*)<sym> = t444;

    // 0x180ece201: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t445;
    *(uint8_t*)0x7fff001fee1e = t446;
    *(uint8_t*)0x7fff001fee1d = t447;
    *(uint8_t*)0x7fff001fee1c = t448;
    *(uint8_t*)0x7fff001fee1b = t449;
    *(uint8_t*)0x7fff001fee1a = t450;
    *(uint8_t*)0x7fff001fee19 = t451;
    *(uint64_t*)0x7fff001fee18 = v4936;

    // 0x180ece205: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v4805;

    // 0x180ece244: movdqu xmmword ptr [rcx + r15], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x11e665b8b7a96400;

    // 0x180ece2f4: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x11;
    *(uint8_t*)0x7fff001fedbe = 0xa6;
    *(uint8_t*)0x7fff001fedbd = 0x65;
    *(uint8_t*)0x7fff001fedbc = 0xc9;
    *(uint8_t*)0x7fff001fedbb = 0x38;
    *(uint8_t*)0x7fff001fedba = 0x6;
    *(uint8_t*)0x7fff001fedb9 = 0x1c;
    *(uint64_t*)0x7fff001fedb8 = v5326;

    // 0x180ece361: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xec;
    *(uint64_t*)0x7fff001fedc0 = v5456;

    // 0x180ece36c: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5479;

    // 0x180ece3d9: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0xf2;
    *(uint8_t*)0x7fff001fedce = 0x66;
    *(uint8_t*)0x7fff001fedcd = 0x76;
    *(uint8_t*)0x7fff001fedcc = 0x34;
    *(uint8_t*)0x7fff001fedcb = 0xa8;
    *(uint8_t*)0x7fff001fedca = 0x9;
    *(uint8_t*)0x7fff001fedc9 = 0x9c;
    *(uint64_t*)0x7fff001fedc8 = v5601;

    // 0x180ece4a3: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5839;

    // 0x180ece4f0: cmp r14, rax
    *(bytes<0>*)<sym> = 0x331fb02ce384c28e;

    // 0x180ece501: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5944;

    // 0x180ece5b3: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t452;
    *(uint8_t*)0x7fff001fed2e = t453;
    *(uint8_t*)0x7fff001fed2d = t454;
    *(uint8_t*)0x7fff001fed2c = t455;
    *(uint8_t*)0x7fff001fed2b = t456;
    *(uint8_t*)0x7fff001fed2a = t457;
    *(uint8_t*)0x7fff001fed29 = t458;
    *(uint64_t*)0x7fff001fed28 = v6151;

    // 0x180ece5f6: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x8;

    // 0x180ece601: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6252;

    // 0x180ece628: mov dword ptr [rbp - 0xc4], ecx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = t459;
    *(uint32_t*)0x7fff001fed6c = t460;

    // 0x180ece66b: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6374;

    // 0x180ece67a: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x93;
    *(uint8_t*)0x7fff001fed9e = 0xb7;
    *(uint8_t*)0x7fff001fed9d = 0x50;
    *(uint8_t*)0x7fff001fed9c = 0xd1;
    *(uint8_t*)0x7fff001fed9b = 0x67;
    *(uint8_t*)0x7fff001fed9a = 0x41;
    *(uint8_t*)0x7fff001fed99 = 0x46;
    *(uint64_t*)0x7fff001fed98 = v6403;

    // 0x180ece6dc: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t461;
    *(uint8_t*)0x7fff001feda6 = t462;
    *(uint8_t*)0x7fff001feda5 = t463;
    *(uint8_t*)0x7fff001feda4 = t464;
    *(uint8_t*)0x7fff001feda3 = t465;
    *(uint8_t*)0x7fff001feda2 = t466;
    *(uint8_t*)0x7fff001feda1 = t467;
    *(uint64_t*)0x7fff001feda0 = v6522;

    // 0x180ece6ef: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6551;

    // 0x180ece772: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6710;

    // 0x180ece787: cmp r13, rcx
    *(bytes<0>*)<sym> = t468;

    // 0x180ece7ce: cmp r13, rcx
    *(bytes<0>*)<sym> = t469;

    // 0x180ece807: mov qword ptr [rdi + r12], rcx
    *(uint64_t*)0x7fff001fecb0 = v6871;

    // 0x180ece81f: cmp r13, rcx
    *(bytes<0>*)<sym> = t470;

    // 0x180ece85e: mov qword ptr [rsi + rcx], r12
    *(uint8_t*)0x7fff001fecb7 = 0xf2;
    *(uint8_t*)0x7fff001fecb6 = 0x66;
    *(uint8_t*)0x7fff001fecb5 = 0x76;
    *(uint8_t*)0x7fff001fecb4 = 0x34;
    *(uint8_t*)0x7fff001fecb3 = 0xa8;
    *(uint8_t*)0x7fff001fecb2 = 0x9;
    *(uint8_t*)0x7fff001fecb1 = 0x9c;
    *(uint64_t*)0x7fff001fecb0 = v6962;

    // 0x180ece89b: movzx eax, bl
    *(bytes<0>*)<sym> = t471;
    *(bytes<0>*)<sym> = t472;

    // 0x180ece8e9: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7098;

    // 0x180ece8f4: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7168;

    // 0x180ece91e: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x6;
    *(uint8_t*)0x7fff001fed8c = 0x8e;
    *(uint8_t*)0x7fff001fed8b = 0x88;
    *(uint8_t*)0x7fff001fed8a = 0x68;
    *(uint8_t*)0x7fff001fed89 = 0xd7;
    *(uint64_t*)0x7fff001fed88 = v7228;

    // 0x180ece9c9: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x80;
    *(uint8_t*)0x7fff001fedfa = 0x31;
    *(uint8_t*)0x7fff001fedf9 = 0xd9;
    *(uint64_t*)0x7fff001fedf8 = v7437;

    // 0x180ece9e5: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7472;

    // 0x180ecea01: cmp qword ptr [rbp - 0x108], 0
    *(bytes<0>*)<sym> = v6151;

    // 0x180ecea0d: mov ecx, dword ptr [rbp - 0xc4]
    *(bytes<0>*)<sym> = t460;

    // 0x180ecea13: and ecx, esi
    *(bytes<0>*)<sym> = t473;

    // 0x180ecea15: or ecx, edi
    *(bytes<0>*)<sym> = t474;

    // 0x180ecea34: and r11d, r8d
    *(bytes<0>*)<sym> = t475;

    // 0x180ecea49: and r11d, 1
    *(bytes<0>*)<sym> = t476;

    // 0x180ecea90: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x19;
    *(uint8_t*)0x7fff001fedd1 = 0x56;
    *(uint64_t*)0x7fff001fedd0 = v7658;

    // 0x180eceab7: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t477;
    *(uint8_t*)0x7fff001fed86 = t478;
    *(uint8_t*)0x7fff001fed85 = t479;
    *(uint8_t*)0x7fff001fed84 = t480;
    *(uint8_t*)0x7fff001fed83 = t481;
    *(uint8_t*)0x7fff001fed82 = t482;
    *(uint8_t*)0x7fff001fed81 = t483;
    *(uint64_t*)0x7fff001fed80 = v7693;

    // 0x180ecec89: movzx r8d, sil
    *(bytes<0>*)<sym> = t484;
    *(bytes<0>*)<sym> = t485;

    // 0x180ececb1: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x30;
    *(uint8_t*)0x7fff001fee26 = 0x2f;
    *(uint8_t*)0x7fff001fee25 = 0x9d;
    *(uint8_t*)0x7fff001fee24 = 0xac;
    *(uint8_t*)0x7fff001fee23 = 0x4f;
    *(uint8_t*)0x7fff001fee22 = 0x7c;
    *(uint8_t*)0x7fff001fee21 = 0xe1;
    *(uint64_t*)0x7fff001fee20 = v8238;

    // 0x180ececbc: mov qword ptr [r9], r15
    *(uint8_t*)0x7fff001fee47 = 0x30;
    *(uint8_t*)0x7fff001fee46 = 0x2f;
    *(uint8_t*)0x7fff001fee45 = 0x9d;
    *(uint8_t*)0x7fff001fee44 = 0xac;
    *(uint8_t*)0x7fff001fee43 = 0x4f;
    *(uint8_t*)0x7fff001fee42 = 0x7c;
    *(uint8_t*)0x7fff001fee41 = 0xe1;
    *(uint64_t*)0x7fff001fee40 = v8238;

    // 0x180ececc6: mov qword ptr [r9 + 0x38], r15
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x6;
    *(uint8_t*)0x7fff001fee7c = 0x8e;
    *(uint8_t*)0x7fff001fee7b = 0x88;
    *(uint8_t*)0x7fff001fee7a = 0x68;
    *(uint8_t*)0x7fff001fee79 = 0xd7;
    *(uint64_t*)0x7fff001fee78 = v8264;

    // 0x180ececce: mov qword ptr [r9 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x1;
    *(uint8_t*)0x7fff001feebb = 0x80;
    *(uint8_t*)0x7fff001feeba = 0x31;
    *(uint8_t*)0x7fff001feeb9 = 0xd9;
    *(uint64_t*)0x7fff001feeb8 = v8277;

    // 0x180ececd9: mov qword ptr [r9 + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v8290;

    // 0x180ecece0: mov qword ptr [r9 + 0xb8], r13
    *(uint8_t*)0x7fff001feeff = t486;
    *(uint8_t*)0x7fff001feefe = t487;
    *(uint8_t*)0x7fff001feefd = t488;
    *(uint8_t*)0x7fff001feefc = t489;
    *(uint8_t*)0x7fff001feefb = t490;
    *(uint8_t*)0x7fff001feefa = t491;
    *(uint8_t*)0x7fff001feef9 = t492;
    *(uint64_t*)0x7fff001feef8 = v7607;

    // 0x180ececeb: mov qword ptr [r9 + 0xc8], r15
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x19;
    *(uint8_t*)0x7fff001fef09 = 0x56;
    *(uint64_t*)0x7fff001fef08 = v8314;

    // 0x180ececf9: mov qword ptr [r9 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t493;
    *(uint8_t*)0x7fff001fef36 = t494;
    *(uint8_t*)0x7fff001fef35 = t495;
    *(uint8_t*)0x7fff001fef34 = t496;
    *(uint8_t*)0x7fff001fef33 = t497;
    *(uint8_t*)0x7fff001fef32 = t498;
    *(uint8_t*)0x7fff001fef31 = t499;
    *(uint64_t*)0x7fff001fef30 = v8327;

    // 0x180eced00: mov qword ptr [r9 + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7791;

    // 0x180eced07: mov qword ptr [r9 + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t500;
    *(uint8_t*)0x7fff001fef66 = t501;
    *(uint8_t*)0x7fff001fef65 = t502;
    *(uint8_t*)0x7fff001fef64 = t503;
    *(uint8_t*)0x7fff001fef63 = t504;
    *(uint8_t*)0x7fff001fef62 = t505;
    *(uint8_t*)0x7fff001fef61 = t506;
    *(uint64_t*)0x7fff001fef60 = v7895;

    // 0x180eced0e: mov qword ptr [r9 + 0x138], r12
    *(uint8_t*)0x7fff001fef7f = t507;
    *(uint8_t*)0x7fff001fef7e = t508;
    *(uint8_t*)0x7fff001fef7d = t509;
    *(uint8_t*)0x7fff001fef7c = t510;
    *(uint8_t*)0x7fff001fef7b = t511;
    *(uint8_t*)0x7fff001fef7a = t512;
    *(uint8_t*)0x7fff001fef79 = t513;
    *(uint64_t*)0x7fff001fef78 = v7863;

    // 0x180eced15: mov qword ptr [r9 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8146;

    // 0x180eced1c: mov qword ptr [r9 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t514;
    *(uint8_t*)0x7fff001fefbe = t515;
    *(uint8_t*)0x7fff001fefbd = t516;
    *(uint8_t*)0x7fff001fefbc = t517;
    *(uint8_t*)0x7fff001fefbb = t518;
    *(uint8_t*)0x7fff001fefba = t519;
    *(uint8_t*)0x7fff001fefb9 = t520;
    *(uint64_t*)0x7fff001fefb8 = v8170;

    // 0x180eced29: movzx ecx, cl
    *(bytes<0>*)<sym> = t521;
    *(bytes<0>*)<sym> = t522;

    // 0x180eced3d: mov qword ptr [r9 + 0x180], rcx
    *(uint8_t*)0x7fff001fefc7 = t523;
    *(uint8_t*)0x7fff001fefc6 = t524;
    *(uint8_t*)0x7fff001fefc5 = t525;
    *(uint8_t*)0x7fff001fefc4 = t526;
    *(uint8_t*)0x7fff001fefc3 = t527;
    *(uint8_t*)0x7fff001fefc2 = t528;
    *(uint8_t*)0x7fff001fefc1 = t529;
    *(uint64_t*)0x7fff001fefc0 = v8423;

    // 0x180eced44: mov qword ptr [r9 + 0x188], rax
    *(uint8_t*)0x7fff001fefcf = t530;
    *(uint8_t*)0x7fff001fefce = t531;
    *(uint8_t*)0x7fff001fefcd = t532;
    *(uint8_t*)0x7fff001fefcc = t533;
    *(uint8_t*)0x7fff001fefcb = t534;
    *(uint8_t*)0x7fff001fefca = t535;
    *(uint8_t*)0x7fff001fefc9 = t536;
    *(uint64_t*)0x7fff001fefc8 = v8431;

    // 0x180ecedb8: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xf6;
    *(uint8_t*)0x7fff001fefde = 0xea;
    *(uint8_t*)0x7fff001fefdd = 0x50;
    *(uint8_t*)0x7fff001fefdc = 0x7;
    *(uint8_t*)0x7fff001fefdb = 0x8e;
    *(uint8_t*)0x7fff001fefda = 0xaa;
    *(uint8_t*)0x7fff001fefd9 = 0xf;
    *(uint64_t*)0x7fff001fefd8 = v8555;

    // 0x1803e32ff: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x33;
    *(uint64_t*)0x7fff001fee38 = 0x1803e3304;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t537;

    // 0x1803e330c: call qword ptr [rax + 0x110]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x33;
    *(uint64_t*)0x7fff001feff8 = 0x1803e3312;

    // 0x15a8: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
