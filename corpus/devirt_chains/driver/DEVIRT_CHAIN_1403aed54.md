# Devirtualized pseudocode — chain driver_1403aed54

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403aed54` |
| seed | `0xd2d6ef0bed7b3b4` |
| insns_emulated | `3606` |
| expected_insns | `1191` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3a0f22aff8a6a263` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1133 |
| raw mem_writes | 6009 |
| stmts after lifting | 2574 |
| constant-only writes before fold | 1354 |
| constant-only writes after fold  | 1354 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 690 |
| CSE duplicate RHS avoided | 73 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.90 |

## Final register state (meta.final_regs)

```
   rax = 0x79d3524c63f4332e
   rcx = 0xde7644ce0d7b5950
   rdx = 0x3a0f22aff8a69037
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x3a0f22aff8a6a265
```

## CSE common sub-expressions

```
    t1 = (v4096 * v3840)
    t2 = zext<?>(v4102)
    t3 = zext<?>(v4107)
    t4 = zext<?>(v4117)
    t5 = zext<?>(v4126)
    t6 = (v4152 >> 0x16)
    t7 = concat(0x0, (((~(v4170) & ~(v4174)) == 1) ? 0x1 : 0x0))
    t8 = zext<?>(v4178)
    t9 = zext<?>(v4194)
   t10 = zext<?>(v4210)
   t11 = (v4211 << 0x16)
   t12 = (v4221 | v4127)
   t13 = zext<?>(v4235)
   t14 = (v4250 >> 0x2c)
   t15 = zext<?>(v4278)
   t16 = concat(0x0, (((~(v4296) & ~(v4300)) == 1) ? 0x1 : 0x0))
   t17 = concat(0x0, ((v4316 == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v4320)
   t19 = zext<?>(v4328)
   t20 = zext<?>(v4336)
   t21 = (v4337 << 0x2c)
   t22 = (v4228 & v4352)
   t23 = (v4354 | v4345)
   t24 = (v4370 - v4361)
   t25 = concat(extract<63:8>(v4380), v3988)
   t26 = zext<?>(v4439)
   t27 = zext<?>(v4444)
   t28 = zext<?>(v4462)
   t29 = zext<?>(v4470)
   t30 = concat(0x0, (((~(v4518) & ~(v4522)) == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v4526)
   t32 = zext<?>(v4537)
   t33 = zext<?>(v4553)
   t34 = zext<?>(v4564)
   t35 = (v4554 << 0x16)
   t36 = (v4572 | v4471)
   t37 = zext<?>(v4603)
   t38 = concat(0x0, (((~(v4621) & ~(v4625)) == 1) ? 0x1 : 0x0))
   t39 = concat(0x0, ((v4641 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v4645)
   t41 = zext<?>(v4653)
   t42 = zext<?>(v4661)
   t43 = (v4579 & v4670)
   t44 = (v4662 << 0x2c)
   t45 = (v4672 | v4679)
   t46 = (v4695 - v4686)
   t47 = zext<?>(v4726)
   t48 = concat(extract<63:8>(v4727), 0x0)
   t49 = zext<?>(v4736)
   t50 = zext<?>(v4741)
   t51 = concat(extract<63:8>(v4737), -(extract<7:0>((v4729 + v4729))))
   t52 = concat(extract<63:8>(v4739), 0x0)
   t53 = concat(extract<63:8>(v4380), 0x0)
   t54 = concat(extract<63:8>(v4737), (-(extract<7:0>((v4729 + v4729))) & 0x1f))
   t55 = concat(0x0, -(zext<?>(v4814)))
   t56 = concat(0x0, (-(zext<?>(v4814)) << 0x5))
   t57 = concat(0x0, ((-(zext<?>(v4814)) << 0x5) | (-(extract<7:0>((v4729 + v4729))) & 0x1f)))
   t58 = (v4925 ^ v4921)
   t59 = (v4927 * v4921)
   t60 = (v4938 >> 0x3c)
   t61 = (v4947 >> 0x20)
   t62 = (v4949 >> (zext<64>(extract<7:0>(v4940)) & 0x3f))
   t63 = (v4956 ^ v4934)
   t64 = (v4984 * v4921)
   t65 = (v4997 ^ v4995)
   t66 = (v4999 * v4995)
   t67 = (v5010 >> 0x3c)
   t68 = (v5019 >> 0x20)
   t69 = (v5021 >> (zext<64>(extract<7:0>(v5012)) & 0x3f))
   t70 = (v5028 ^ v5006)
   t71 = (v5035 * v4995)
   t72 = (v5042 ^ v4991)
   t73 = (v5110 ^ v5103)
   t74 = concat(0x0, ((v5124 == 0) ? 0x1 : 0x0))
   t75 = (v5141 ^ v5139)
   t76 = (v5143 * v5139)
   t77 = (v5154 >> 0x3c)
   t78 = (v5163 >> 0x20)
   t79 = (v5165 >> (zext<64>(extract<7:0>(v5156)) & 0x3f))
   t80 = (v5172 ^ v5150)
   t81 = (v5183 * v5139)
   t82 = (v5190 ^ v4991)
   t83 = (v5214 ^ v5207)
   t84 = concat(0x0, ((v5228 == 0) ? 0x1 : 0x0))
   t85 = (v5223 | v5119)
   t86 = concat(0x0, ((v5255 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v5259)
   t88 = (v4923 ^ v5269)
   t89 = (v5271 * v5269)
   t90 = (v5282 >> 0x3c)
   t91 = (v5291 >> 0x20)
   t92 = (v5293 >> (zext<64>(extract<7:0>(v5284)) & 0x3f))
   t93 = (v5300 ^ v5278)
   t94 = (v5322 * v5269)
   t95 = (v5329 ^ v5194)
   t96 = concat(0x0, ((v5355 == 0) ? 0x1 : 0x0))
   t97 = concat(0x0, ((v5355 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v5383)
   t99 = (v5402 * v4965)
  t100 = (v5404 + v5095)
  t101 = (v5435 - v5418)
  t102 = (v5451 + v5443)
  t103 = (v5309 + v5418)
  t104 = (v5470 - v5418)
  t105 = (v5478 + v5496)
  t106 = (v5486 - v5496)
  t107 = (v5518 + v5510)
  t108 = (v5568 - v5530)
  t109 = (v5570 - v5564)
  t110 = (v5580 - v5578)
  t111 = (v5596 + v5588)
  t112 = (v5665 ^ v5661)
  t113 = (v5667 * v5661)
  t114 = (v5678 >> 0x3c)
  t115 = (v5687 >> 0x20)
  t116 = (v5689 >> (zext<64>(extract<7:0>(v5680)) & 0x3f))
  t117 = (v5696 ^ v5674)
  t118 = (v5712 ^ v5710)
  t119 = (v5714 * v5710)
  t120 = (v5725 >> 0x3c)
  t121 = (v5734 >> 0x20)
  t122 = (v5736 >> (zext<64>(extract<7:0>(v5727)) & 0x3f))
  t123 = (v5703 * v5661)
  t124 = (v5743 ^ v5721)
  t125 = (v5754 * v5710)
  t126 = (v5750 ^ v5761)
  t127 = (v5774 ^ v5772)
  t128 = (v5776 * v5772)
  t129 = (v5787 >> 0x3c)
  t130 = (v5796 >> 0x20)
  t131 = (v5798 >> (zext<64>(extract<7:0>(v5789)) & 0x3f))
  t132 = (v5812 + v5765)
  t133 = (v5805 ^ v5783)
  t134 = (v5822 * v5772)
  t135 = (v5829 ^ v5761)
  t136 = concat(extract<63:8>(v5833), ((v5848 == 1) ? 0x1 : 0x0))
  t137 = (v5858 ^ v5856)
  t138 = (v5860 * v5856)
  t139 = (v5871 >> 0x3c)
  t140 = (v5880 >> 0x20)
  t141 = (v5882 >> (zext<64>(extract<7:0>(v5873)) & 0x3f))
  t142 = (v5889 ^ v5867)
  t143 = (v5896 * v5856)
  t144 = (v5903 ^ v5761)
  t145 = concat(0x0, ((v5929 == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v5933)
  t147 = (v5945 ^ v5943)
  t148 = (v5947 * v5943)
  t149 = (v5958 >> 0x3c)
  t150 = (v5967 >> 0x20)
  t151 = (v5969 >> (zext<64>(extract<7:0>(v5960)) & 0x3f))
  t152 = (v5976 ^ v5954)
  t153 = (v5983 * v5943)
  t154 = (v5990 ^ v5761)
  t155 = concat(extract<63:8>(v6001), (((v5929 == 1) ? 0x1 : 0x0) & ((v5848 == 1) ? 0x1 : 0x0)))
  t156 = concat(0x0, ((v6025 == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v6029)
  t158 = zext<?>(v6144)
  t159 = zext<?>(v6147)
  t160 = (v5814 * v6148)
  t161 = (v6352 ^ v6350)
  t162 = (v6354 * v6350)
  t163 = (v6365 >> 0x3c)
  t164 = (v6374 >> 0x20)
  t165 = (v6376 >> (zext<64>(extract<7:0>(v6367)) & 0x3f))
  t166 = (v6383 ^ v6361)
  t167 = (v6390 * v6350)
  t168 = (v6397 ^ v4991)
  t169 = (v6426 - v6166)
  t170 = (v6436 + v6166)
  t171 = (v6401 - v6442)
  t172 = (v6452 + v6444)
  t173 = zext<?>(v6464)
  t174 = (v6454 * v6465)
  t175 = (v6442 + v6483)
  t176 = (v6517 - v6509)
  t177 = (v6613 - v6509)
  t178 = (v6615 - v6527)
  t179 = (v6631 + v6623)
  t180 = (v6678 - v6509)
  t181 = (v6680 - v6676)
  t182 = (v6745 - v6509)
  t183 = (v6752 - v6527)
  t184 = (v6790 + v6782)
  t185 = (v6166 + v3827)
  t186 = (v6800 + v6436)
  t187 = (v6808 + v6483)
  t188 = (v6816 + v6676)
  t189 = (v6832 + v6844)
  t190 = (v6921 - v6923)
  t191 = (v6894 + v6925)
  t192 = (v6933 * v6465)
  t193 = (v6945 * v6923)
  t194 = (v6917 - v6941)
  t195 = (v6951 + v6947)
  t196 = (v6925 - v6941)
  t197 = (v6967 + v6975)
  t198 = (v6959 - v6981)
  t199 = (v7001 + v6967)
  t200 = (v6967 - v6981)
  t201 = (v7032 + v7024)
  t202 = (v7008 - v6981)
  t203 = (v7070 + v7062)
  t204 = (v7082 + v6923)
  t205 = (v7086 + v6941)
  t206 = (v7094 + v6981)
  t207 = (v7149 - v7142)
  t208 = (v7159 + v7151)
  t209 = (v7169 | v5230)
  t210 = (v7189 | v7182)
  t211 = (v7171 | v7191)
  t212 = (v7214 | v7200)
  t213 = (v7161 * v7221)
  t214 = (v7241 + v7249)
  t215 = (v7274 * v6975)
  t216 = (v7280 * v6975)
  t217 = (v7295 * v7293)
  t218 = (v7297 + v7276)
  t219 = (v7289 * v7272)
  t220 = (v7313 * v6975)
  t221 = (v6975 * v7293)
  t222 = (v7315 + v7309)
  t223 = (v7319 + v7309)
  t224 = zext<?>(v7384)
  t225 = concat(extract<63:8>(v7385), (((v6025 == 1) ? 0x1 : 0x0) & ((v5848 == 1) ? 0x1 : 0x0)))
  t226 = zext<?>(v7395)
  t227 = zext<?>(v7398)
  t228 = zext<?>(v7401)
  t229 = zext<?>(v7449)
  t230 = concat(extract<63:8>(v7450), (((v5355 == 1) ? 0x1 : 0x0) & v5266))
  t231 = zext<?>(v7487)
  t232 = zext<?>(v7490)
  t233 = zext<?>(v7507)
  t234 = zext<?>(v7529)
  t235 = zext<?>(v7537)
  t236 = (v7545 * v7538)
  t237 = (v7538 * v7551)
  t238 = extract<127:64>((zext<?>(v7538) * 0x479a93ed78ef3376))
  t239 = (v7554 + v7547)
  t240 = (v7553 + v7566)
  t241 = ((v7576 + v7558) + zext<?>(v7570))
  t242 = (v7668 ^ v7664)
  t243 = (v7670 * v7664)
  t244 = (v7681 >> 0x3c)
  t245 = (v7690 >> 0x20)
  t246 = (v7692 >> (zext<64>(extract<7:0>(v7683)) & 0x3f))
  t247 = zext<?>(v7706)
  t248 = (v7666 ^ v7714)
  t249 = (v7716 * v7714)
  t250 = (v7727 >> 0x3c)
  t251 = (v7736 >> 0x20)
  t252 = (v7738 >> (zext<64>(extract<7:0>(v7729)) & 0x3f))
  t253 = zext<?>(v7752)
  t254 = zext<?>(v7757)
  t255 = zext<?>(v7765)
  t256 = zext<?>(v7770)
  t257 = concat(extract<63:8>(v7771), (extract<7:0>(v7770) ^ 0x27))
  t258 = concat(extract<63:8>(v7771), ((extract<7:0>(v7770) ^ 0x27) + 0xb6))
  t259 = zext<?>(v7807)
  t260 = (v8104 - v8102)
  t261 = (v8106 - v8044)
  t262 = (v8122 + v8114)
  t263 = (v8124 * v7221)
  t264 = (v8158 & v8154)
  t265 = (v8160 + v8160)
  t266 = (v8154 + v8156)
  t267 = (v8175 - v8167)
  t268 = (v8195 & v8193)
  t269 = (v8183 & v8193)
  t270 = (v8185 & v8193)
  t271 = (v8132 + v8146)
  t272 = (v8146 - v8226)
  t273 = (v8228 * v7827)
  t274 = (v8242 >> 0x24)
  t275 = (v8156 >> 0x23)
  t276 = zext<?>(v8258)
  t277 = concat(0x0, (((~(v8275) & ~(v8279)) == 1) ? 0x1 : 0x0))
  t278 = zext<?>(v8283)
  t279 = zext<?>(v8423)
  t280 = zext<?>(v8432)
  t281 = zext<?>(v8441)
  t282 = (v8442 << 0x24)
  t283 = (v8211 - v8226)
  t284 = (v8457 + v8450)
  t285 = (v8465 - v8238)
  t286 = (v8483 + v8238)
  t287 = (v8226 + v8487)
  t288 = -(v8487)
  t289 = (v8652 * v8654)
  t290 = (v8660 * v8654)
  t291 = (v8666 + v8662)
  t292 = (v8668 + 0x824bc)
  t293 = (v8662 - v8684)
  t294 = (v8696 + v8688)
  t295 = (v8698 * v8236)
  t296 = (v8688 - v8706)
  t297 = (v8718 + v8710)
  t298 = (v8710 - v8728)
  t299 = (v8740 + v8732)
  t300 = (v8762 + v8754)
  t301 = (v8784 + v8776)
  t302 = (v8656 + v3892)
  t303 = (v8798 + v8684)
  t304 = (v8806 + v8706)
  t305 = (v8814 + v8728)
  t306 = (v8854 + v8846)
  t307 = (v8856 + v8301)
  t308 = (v9014 * v9012)
  t309 = (v9020 >> 0x20)
  t310 = (v9029 >> 0x3c)
  t311 = (v9022 >> (zext<64>(extract<7:0>(v9031)) & 0x3f))
  t312 = (v9038 ^ v9016)
  t313 = (v9045 * v9012)
  t314 = (v9052 ^ v8956)
  t315 = concat(extract<63:8>(v8950), 0x0)
  t316 = (v9067 * v9056)
  t317 = (v9073 ^ v8956)
  t318 = (v9075 ^ v9069)
  t319 = (v9089 * v9056)
  t320 = (v9095 - v9091)
  t321 = extract<63:56>(v2048)
  t322 = extract<55:48>(v2048)
  t323 = extract<47:40>(v2048)
  t324 = extract<39:32>(v2048)
  t325 = extract<31:24>(v2048)
  t326 = extract<23:16>(v2048)
  t327 = extract<15:8>(v2048)
  t328 = extract<63:56>(v2050)
  t329 = extract<55:48>(v2050)
  t330 = extract<47:40>(v2050)
  t331 = extract<39:32>(v2050)
  t332 = extract<31:24>(v2050)
  t333 = extract<23:16>(v2050)
  t334 = extract<15:8>(v2050)
  t335 = extract<63:56>(v2054)
  t336 = extract<55:48>(v2054)
  t337 = extract<47:40>(v2054)
  t338 = extract<39:32>(v2054)
  t339 = extract<31:24>(v2054)
  t340 = extract<23:16>(v2054)
  t341 = extract<15:8>(v2054)
  t342 = extract<63:56>(v2058)
  t343 = extract<55:48>(v2058)
  t344 = extract<47:40>(v2058)
  t345 = extract<39:32>(v2058)
  t346 = extract<31:24>(v2058)
  t347 = extract<23:16>(v2058)
  t348 = extract<15:8>(v2058)
  t349 = extract<63:56>(v2056)
  t350 = extract<55:48>(v2056)
  t351 = extract<47:40>(v2056)
  t352 = extract<39:32>(v2056)
  t353 = extract<31:24>(v2056)
  t354 = extract<23:16>(v2056)
  t355 = extract<15:8>(v2056)
  t356 = extract<63:56>(v2051)
  t357 = extract<55:48>(v2051)
  t358 = extract<47:40>(v2051)
  t359 = extract<39:32>(v2051)
  t360 = extract<31:24>(v2051)
  t361 = extract<23:16>(v2051)
  t362 = extract<15:8>(v2051)
  t363 = extract<63:56>(v2053)
  t364 = extract<55:48>(v2053)
  t365 = extract<47:40>(v2053)
  t366 = extract<39:32>(v2053)
  t367 = extract<31:24>(v2053)
  t368 = extract<23:16>(v2053)
  t369 = extract<15:8>(v2053)
  t370 = extract<63:56>(v2055)
  t371 = extract<55:48>(v2055)
  t372 = extract<47:40>(v2055)
  t373 = extract<39:32>(v2055)
  t374 = extract<31:24>(v2055)
  t375 = extract<23:16>(v2055)
  t376 = extract<15:8>(v2055)
  t377 = extract<63:56>(v2057)
  t378 = extract<55:48>(v2057)
  t379 = extract<47:40>(v2057)
  t380 = extract<39:32>(v2057)
  t381 = extract<31:24>(v2057)
  t382 = extract<23:16>(v2057)
  t383 = extract<15:8>(v2057)
  t384 = extract<63:56>(v2403)
  t385 = extract<55:48>(v2403)
  t386 = extract<47:40>(v2403)
  t387 = extract<39:32>(v2403)
  t388 = extract<31:24>(v2403)
  t389 = extract<23:16>(v2403)
  t390 = extract<15:8>(v2403)
  t391 = extract<63:56>(v2059)
  t392 = extract<55:48>(v2059)
  t393 = extract<47:40>(v2059)
  t394 = extract<39:32>(v2059)
  t395 = extract<31:24>(v2059)
  t396 = extract<23:16>(v2059)
  t397 = extract<15:8>(v2059)
  t398 = extract<63:56>(v2049)
  t399 = extract<55:48>(v2049)
  t400 = extract<47:40>(v2049)
  t401 = extract<39:32>(v2049)
  t402 = extract<31:24>(v2049)
  t403 = extract<23:16>(v2049)
  t404 = extract<15:8>(v2049)
  t405 = extract<63:56>(v3812)
  t406 = extract<55:48>(v3812)
  t407 = extract<47:40>(v3812)
  t408 = extract<39:32>(v3812)
  t409 = extract<31:24>(v3812)
  t410 = extract<23:16>(v3812)
  t411 = extract<15:8>(v3812)
  t412 = extract<63:56>(v3840)
  t413 = extract<55:48>(v3840)
  t414 = extract<47:40>(v3840)
  t415 = extract<39:32>(v3840)
  t416 = extract<31:24>(v3840)
  t417 = extract<23:16>(v3840)
  t418 = extract<15:8>(v3840)
  t419 = extract<63:56>(v3853)
  t420 = extract<55:48>(v3853)
  t421 = extract<47:40>(v3853)
  t422 = extract<39:32>(v3853)
  t423 = extract<31:24>(v3853)
  t424 = extract<23:16>(v3853)
  t425 = extract<15:8>(v3853)
  t426 = extract<63:56>(v3866)
  t427 = extract<55:48>(v3866)
  t428 = extract<47:40>(v3866)
  t429 = extract<39:32>(v3866)
  t430 = extract<31:24>(v3866)
  t431 = extract<23:16>(v3866)
  t432 = extract<15:8>(v3866)
  t433 = extract<63:56>(v3879)
  t434 = extract<55:48>(v3879)
  t435 = extract<47:40>(v3879)
  t436 = extract<39:32>(v3879)
  t437 = extract<31:24>(v3879)
  t438 = extract<23:16>(v3879)
  t439 = extract<15:8>(v3879)
  t440 = extract<63:56>(v3931)
  t441 = extract<55:48>(v3931)
  t442 = extract<47:40>(v3931)
  t443 = extract<39:32>(v3931)
  t444 = extract<31:24>(v3931)
  t445 = extract<23:16>(v3931)
  t446 = extract<15:8>(v3931)
  t447 = extract<63:56>(v3944)
  t448 = extract<55:48>(v3944)
  t449 = extract<47:40>(v3944)
  t450 = extract<39:32>(v3944)
  t451 = extract<31:24>(v3944)
  t452 = extract<23:16>(v3944)
  t453 = extract<15:8>(v3944)
  t454 = extract<63:56>(v3957)
  t455 = extract<55:48>(v3957)
  t456 = extract<47:40>(v3957)
  t457 = extract<39:32>(v3957)
  t458 = extract<31:24>(v3957)
  t459 = extract<23:16>(v3957)
  t460 = extract<15:8>(v3957)
  t461 = extract<31:0>(v4098)
  t462 = (v4102 & 0x3fffff)
  t463 = (v4102 + 0xbc)
  t464 = (v4117 & 0x3fffff)
  t465 = -(v4107)
  t466 = extract<31:0>((v4176 + v4154))
  t467 = (v4178 & 0x3fffff)
  t468 = (v4126 - v4107)
  t469 = (v4178 + zext<?>(v4204))
  t470 = (v4210 & 0x3fffff)
  t471 = extract<63:56>(v4098)
  t472 = extract<55:48>(v4098)
  t473 = extract<47:40>(v4098)
  t474 = extract<39:32>(v4098)
  t475 = extract<31:24>(v4098)
  t476 = extract<23:16>(v4098)
  t477 = extract<15:8>(v4098)
  t478 = (v4235 - v4194)
  t479 = (extract<31:0>(v4263) + zext<?>(v4272))
  t480 = -(v4194)
  t481 = (extract<31:0>(v4318) & extract<31:0>(v4176))
  t482 = (v4320 | extract<31:0>(v4302))
  t483 = (v4328 + v4278)
  t484 = (v4439 + 0xbc)
  t485 = (v4439 & 0x3fffff)
  t486 = (v4444 & 0x3fffff)
  t487 = -(v4462)
  t488 = (extract<31:0>(v4154) + extract<31:0>(v4524))
  t489 = (v4526 & 0x3fffff)
  t490 = (v4470 - v4462)
  t491 = (v4526 + zext<?>(v4547))
  t492 = (v4553 & 0x3fffff)
  t493 = (v4564 - v4537)
  t494 = (extract<31:0>(v4263) + zext<?>(v4597))
  t495 = -(v4537)
  t496 = (extract<31:0>(v4643) & extract<31:0>(v4524))
  t497 = (v4645 | extract<31:0>(v4627))
  t498 = (v4653 + v4603)
  t499 = extract<31:0>(v4384)
  t500 = extract<31:0>((v4729 + v4729))
  t501 = -((-(extract<7:0>((v4729 + v4729))) & 0x1f))
  t502 = extract<63:56>(v4991)
  t503 = extract<55:48>(v4991)
  t504 = extract<47:40>(v4991)
  t505 = extract<39:32>(v4991)
  t506 = extract<31:24>(v4991)
  t507 = extract<23:16>(v4991)
  t508 = extract<15:8>(v4991)
  t509 = extract<31:0>(v5257)
  t510 = ((v5255 == 1) ? 0x1 : 0x0)
  t511 = (v5333 - v5340)
  t512 = ((v5355 == 1) ? 0x1 : 0x0)
  t513 = extract<31:0>(v5372)
  t514 = (v5259 & extract<31:0>(v5372))
  t515 = extract<63:56>(v5384)
  t516 = extract<55:48>(v5384)
  t517 = extract<47:40>(v5384)
  t518 = extract<39:32>(v5384)
  t519 = extract<31:24>(v5383)
  t520 = extract<23:16>(v5383)
  t521 = extract<15:8>(v5383)
  t522 = (v5833 - v5840)
  t523 = ((v5848 == 1) ? 0x1 : 0x0)
  t524 = (v5907 - v5914)
  t525 = extract<31:0>(v5931)
  t526 = (v5994 - v6010)
  t527 = extract<31:0>(v6027)
  t528 = ((v6025 == 1) ? 0x1 : 0x0)
  t529 = (((v5929 == 1) ? 0x1 : 0x0) & ((v5848 == 1) ? 0x1 : 0x0))
  t530 = zext<?>(v6143)
  t531 = (v6144 & v6029)
  t532 = extract<63:56>(v6148)
  t533 = extract<55:48>(v6148)
  t534 = extract<47:40>(v6148)
  t535 = extract<39:32>(v6148)
  t536 = extract<31:24>(v6147)
  t537 = extract<23:16>(v6147)
  t538 = extract<15:8>(v6147)
  t539 = (v5383 & 0x1)
  t540 = extract<63:56>(v6465)
  t541 = extract<55:48>(v6465)
  t542 = extract<47:40>(v6465)
  t543 = extract<39:32>(v6465)
  t544 = extract<31:24>(v6464)
  t545 = extract<23:16>(v6464)
  t546 = extract<15:8>(v6464)
  t547 = extract<63:56>(v6854)
  t548 = extract<55:48>(v6854)
  t549 = extract<47:40>(v6854)
  t550 = extract<39:32>(v6854)
  t551 = extract<31:24>(v6854)
  t552 = extract<23:16>(v6854)
  t553 = extract<15:8>(v6854)
  t554 = extract<63:56>(v7221)
  t555 = extract<55:48>(v7221)
  t556 = extract<47:40>(v7221)
  t557 = extract<39:32>(v7221)
  t558 = extract<31:24>(v7221)
  t559 = extract<23:16>(v7221)
  t560 = extract<15:8>(v7221)
  t561 = extract<63:56>(v7253)
  t562 = extract<55:48>(v7253)
  t563 = extract<47:40>(v7253)
  t564 = extract<39:32>(v7253)
  t565 = extract<31:24>(v7253)
  t566 = extract<23:16>(v7253)
  t567 = extract<15:8>(v7253)
  t568 = extract<63:56>(v7365)
  t569 = extract<55:48>(v7365)
  t570 = extract<47:40>(v7365)
  t571 = extract<39:32>(v7365)
  t572 = extract<31:24>(v7365)
  t573 = extract<23:16>(v7365)
  t574 = extract<15:8>(v7365)
  t575 = (((v6025 == 1) ? 0x1 : 0x0) & ((v5848 == 1) ? 0x1 : 0x0))
  t576 = zext<?>(v7394)
  t577 = (v7398 & v7395)
  t578 = (((v5355 == 1) ? 0x1 : 0x0) & v5266)
  t579 = zext<?>(v7486)
  t580 = (v7487 & 0x1)
  t581 = (0x1 | v7401)
  t582 = (v7507 | v7490)
  t583 = (v7529 | 0x1)
  t584 = (extract<31:0>(v7677) ^ extract<31:0>(v7699))
  t585 = (0x6cdda255 * v7706)
  t586 = (extract<31:0>(v7723) ^ extract<31:0>(v7745))
  t587 = (0x58da562f * v7757)
  t588 = (v7765 ^ v7752)
  t589 = extract<31:0>(v7799)
  t590 = (extract<31:0>(v8251) & 0x6e97364)
  t591 = (v8211 - v8204)
  t592 = (extract<31:0>(v8281) | v8258)
  t593 = (v8204 - v8197)
  t594 = extract<63:56>(v8301)
  t595 = extract<55:48>(v8301)
  t596 = extract<47:40>(v8301)
  t597 = extract<39:32>(v8301)
  t598 = extract<31:24>(v8301)
  t599 = extract<23:16>(v8301)
  t600 = extract<15:8>(v8301)
  t601 = extract<63:56>(v7132)
  t602 = extract<55:48>(v7132)
  t603 = extract<47:40>(v7132)
  t604 = extract<39:32>(v7132)
  t605 = extract<31:24>(v7132)
  t606 = extract<23:16>(v7132)
  t607 = extract<15:8>(v7132)
  t608 = extract<63:56>(v8325)
  t609 = extract<55:48>(v8325)
  t610 = extract<47:40>(v8325)
  t611 = extract<39:32>(v8325)
  t612 = extract<31:24>(v8325)
  t613 = extract<23:16>(v8325)
  t614 = extract<15:8>(v8325)
  t615 = extract<63:56>(v8338)
  t616 = extract<55:48>(v8338)
  t617 = extract<47:40>(v8338)
  t618 = extract<39:32>(v8338)
  t619 = extract<31:24>(v8338)
  t620 = extract<23:16>(v8338)
  t621 = extract<15:8>(v8338)
  t622 = extract<63:56>(v8375)
  t623 = extract<55:48>(v8375)
  t624 = extract<47:40>(v8375)
  t625 = extract<39:32>(v8375)
  t626 = extract<31:24>(v8375)
  t627 = extract<23:16>(v8375)
  t628 = extract<15:8>(v8375)
  t629 = extract<63:56>(v8218)
  t630 = extract<55:48>(v8218)
  t631 = extract<47:40>(v8218)
  t632 = extract<39:32>(v8218)
  t633 = extract<31:24>(v8218)
  t634 = extract<23:16>(v8218)
  t635 = extract<15:8>(v8218)
  t636 = (extract<31:0>(v8244) + zext<?>(v8293))
  t637 = (v8423 - v8283)
  t638 = (v8432 + 0x374b9b2)
  t639 = extract<63:56>(v8526)
  t640 = extract<55:48>(v8526)
  t641 = extract<47:40>(v8526)
  t642 = extract<39:32>(v8526)
  t643 = extract<31:24>(v8526)
  t644 = extract<23:16>(v8526)
  t645 = extract<15:8>(v8526)
  t646 = extract<63:56>(v8920)
  t647 = extract<55:48>(v8920)
  t648 = extract<47:40>(v8920)
  t649 = extract<39:32>(v8920)
  t650 = extract<31:24>(v8920)
  t651 = extract<23:16>(v8920)
  t652 = extract<15:8>(v8920)
  t653 = extract<63:56>(v8950)
  t654 = extract<55:48>(v8950)
  t655 = extract<47:40>(v8950)
  t656 = extract<39:32>(v8950)
  t657 = extract<31:24>(v8950)
  t658 = extract<23:16>(v8950)
  t659 = extract<15:8>(v8950)
  t660 = extract<7:0>(v9091)
  t661 = (0x2 * extract<7:0>(v9091))
  t662 = (0x3 * extract<7:0>(v9091))
  t663 = (0x4 * extract<7:0>(v9091))
  t664 = (0x5 * extract<7:0>(v9091))
  t665 = (0x6 * extract<7:0>(v9091))
  t666 = (0x7 * extract<7:0>(v9091))
  t667 = (0x8 * extract<7:0>(v9091))
  t668 = (0x9 * extract<7:0>(v9091))
  t669 = (0xa * extract<7:0>(v9091))
  t670 = (0xb * extract<7:0>(v9091))
  t671 = (0xc * extract<7:0>(v9091))
  t672 = (0xd * extract<7:0>(v9091))
  t673 = (0xe * extract<7:0>(v9091))
  t674 = (0xf * extract<7:0>(v9091))
  t675 = (0x10 * extract<7:0>(v9091))
  t676 = (0x11 * extract<7:0>(v9091))
  t677 = (0x12 * extract<7:0>(v9091))
  t678 = (0x13 * extract<7:0>(v9091))
  t679 = (0x14 * extract<7:0>(v9091))
  t680 = (0x15 * extract<7:0>(v9091))
  t681 = (0x16 * extract<7:0>(v9091))
  t682 = (0x17 * extract<7:0>(v9091))
  t683 = (0x18 * extract<7:0>(v9091))
  t684 = (0x19 * extract<7:0>(v9091))
  t685 = (0x1a * extract<7:0>(v9091))
  t686 = (0x1b * extract<7:0>(v9091))
  t687 = (0x1c * extract<7:0>(v9091))
  t688 = (0x1d * extract<7:0>(v9091))
  t689 = (0x1e * extract<7:0>(v9091))
  t690 = (0x1f * extract<7:0>(v9091))
  t691 = (0x20 * extract<7:0>(v9091))
  t692 = (0x21 * extract<7:0>(v9091))
  t693 = (0x22 * extract<7:0>(v9091))
  t694 = (0x23 * extract<7:0>(v9091))
  t695 = (0x24 * extract<7:0>(v9091))
  t696 = (0x25 * extract<7:0>(v9091))
  t697 = (0x26 * extract<7:0>(v9091))
  t698 = (0x27 * extract<7:0>(v9091))
  t699 = (0x28 * extract<7:0>(v9091))
  t700 = (0x29 * extract<7:0>(v9091))
  t701 = (0x2a * extract<7:0>(v9091))
  t702 = (0x2b * extract<7:0>(v9091))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141feb194: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141904ad5: mov rbp, rsp
    rbp = v2770;

    // 0x141904adf: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141904aeb: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x141904af3: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141904b32: mov rax, rsi
    rax = v2865;

    // 0x141904b4a: mov rcx, rsi
    rcx = v2882;

    // 0x141904b5d: imul rsi, rax
    rsi = v2913;

    // 0x141904ba4: mov rdi, r9
    rdi = v2805;

    // 0x141904ba7: xor rdi, rsi
    rdi = v3012;

    // 0x141904bae: mov rcx, rdi
    rcx = v3023;

    // 0x141904bb5: mov rax, rdi
    rax = v3023;

    // 0x141904bcc: mov r8, r9
    r8 = v2805;

    // 0x141904bcf: mov r10, r9
    r10 = v2805;

    // 0x141904bd2: xor r8, rdi
    r8 = v3059;

    // 0x141904bd9: mov rcx, r8
    rcx = v3072;

    // 0x141904be0: mov r9, r8
    r9 = v3072;

    // 0x141904c1c: mov r8, r10
    r8 = v3063;

    // 0x141904c1f: xor r8, rdi
    r8 = v3163;

    // 0x141904c26: mov rcx, r8
    rcx = v3174;

    // 0x141904c2d: mov r9, r8
    r9 = v3174;

    // 0x141904c6d: mov r9, r10
    r9 = v3063;

    // 0x141904c70: mov r11, r10
    r11 = v3063;

    // 0x141904c73: xor r9, rdi
    r9 = v3261;

    // 0x141904c7a: mov rcx, r9
    rcx = v3274;

    // 0x141904c81: mov r10, r9
    r10 = v3274;

    // 0x141904cbc: mov r10, r11
    r10 = v3265;

    // 0x141904cbf: xor r10, rdi
    r10 = v3360;

    // 0x141904cc6: mov rcx, r10
    rcx = v3371;

    // 0x141904ccd: mov rdx, r10
    rdx = v3371;

    // 0x141904ce8: mov r10, r11
    r10 = v3265;

    // 0x141904ceb: mov rax, r11
    rax = v3265;

    // 0x141904cee: xor r10, rdi
    r10 = v3411;

    // 0x141904cf5: mov rcx, r10
    rcx = v3424;

    // 0x141904cfc: mov r11, r10
    r11 = v3424;

    // 0x141904d10: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2999;

    // 0x141904d39: mov r10, rax
    r10 = v3415;

    // 0x141904d43: xor r10, rdi
    r10 = v3498;

    // 0x141904d4a: mov rcx, r10
    rcx = v3520;

    // 0x141904d51: mov r11, r10
    r11 = v3520;

    // 0x141904d8f: xor rax, rsi
    rax = v3604;

    // 0x141904d96: mov rcx, rax
    rcx = v3613;

    // 0x141904d9d: mov r11, rax
    r11 = v3613;

    // 0x141904dcf: or r9, qword ptr [rbp - 0x20]
    r9 = v3358;

    // 0x141904dee: mov rdi, rcx
    rdi = v3716;

    // 0x141904df1: or rdi, rax
    rdi = v3734;

    // 0x141904dfb: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2958;

    // 0x141904e02: or r15, rdi
    r15 = v3749;

    // 0x141904e0c: or r14, r15
    r14 = v3707;

    // 0x141904e19: imul rcx, r14
    rcx = v3794;

    // 0x141904e33: imul rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x141904e43: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141904e4e: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x141904e5a: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141904e66: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141904e72: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141904e81: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141904eab: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x141904eba: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141904ec9: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141904ef1: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2807;

    // 0x141904f0e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2882;

    // 0x141904f22: mov r13, qword ptr [rbp - 0x58]
    r13 = v2835;

    // 0x141904f26: or r13, rax
    r13 = v4019;

    // 0x141904f29: imul rsi, r13
    rsi = v4044;

    // 0x141904f57: imul rcx, rdi
    rcx = t1;

    // 0x141904f5b: lea r11d, [r8 + rcx]
    r11 = t2;

    // 0x141904f5f: mov r15d, r11d
    r15 = t2;

    // 0x141904f62: and r15d, edx
    r15 = t3;

    // 0x141904f6a: add r11d, edi
    r11 = t4;

    // 0x141904f6d: and r11d, edx
    r11 = t5;

    // 0x141904f70: mov r9, r8
    r9 = v4083;

    // 0x141904f7c: mov rsi, rcx
    rsi = v4098;

    // 0x141904f7f: shr rsi, 0x16
    rsi = t6;

    // 0x141904f89: seta r10b
    r10 = t7;

    // 0x141904f8d: lea r14d, [r10 + rsi]
    r14 = t8;

    // 0x141904f98: lea r12d, [r14 + r9]
    r12 = t8;

    // 0x141904f9c: and r12d, edx
    r12 = t9;

    // 0x141904fa2: adc r9d, r14d
    r9 = t10;

    // 0x141904fa5: mov r15d, r9d
    r15 = t10;

    // 0x141904fa8: shl r9, 0x16
    r9 = t11;

    // 0x141904fac: or r9, r11
    r9 = t12;

    // 0x141904faf: and r15d, edx
    r15 = t13;

    // 0x141904fb6: mov r11, rcx
    r11 = v4098;

    // 0x141904fbd: shr r11, 0x2c
    r11 = t14;

    // 0x141904fc4: adc r8d, r11d
    r8 = t15;

    // 0x141904fcd: seta r15b
    r15 = t16;

    // 0x141904fdb: sete r12b
    r12 = t17;

    // 0x141904fdf: and r12d, r10d
    r12 = t18;

    // 0x141904fe2: or r12d, r15d
    r12 = t19;

    // 0x141904fe5: add r12d, r8d
    r12 = t20;

    // 0x141904fe8: shl r12, 0x2c
    r12 = t21;

    // 0x141904ff6: and r9, rax
    r9 = t22;

    // 0x141904ff9: or r9, r12
    r9 = t23;

    // 0x141905003: mov r8, rbx
    r8 = v4368;

    // 0x141905006: sub r8, r9
    r8 = t24;

    // 0x141905009: imul r8, r13
    r8 = v4372;

    // 0x14190500d: mov r8b, byte ptr [r8 + r9]
    r8 = t25;

    // 0x14190501f: mov rax, qword ptr [rbp - 0x10]
    rax = v2882;

    // 0x141905033: imul r10, r13
    r10 = v4407;

    // 0x14190504c: lea r14d, [rax + rcx]
    r14 = t26;

    // 0x141905050: mov r15d, r14d
    r15 = t26;

    // 0x141905053: add r14d, edi
    r14 = t27;

    // 0x14190505c: and r15d, edx
    r15 = t28;

    // 0x14190505f: and r14d, edx
    r14 = t29;

    // 0x141905062: mov r10, rax
    r10 = v4437;

    // 0x141905065: mov r9, rax
    r9 = v4437;

    // 0x14190507a: seta al
    rax = t30;

    // 0x14190507d: add esi, eax
    rsi = t31;

    // 0x14190507f: lea r12d, [rsi + r10]
    r12 = t31;

    // 0x141905083: and r12d, edx
    r12 = t32;

    // 0x141905089: adc r10d, esi
    r10 = t33;

    // 0x14190508c: mov r15d, r10d
    r15 = t33;

    // 0x14190508f: and r15d, edx
    r15 = t34;

    // 0x141905092: shl r10, 0x16
    r10 = t35;

    // 0x141905096: or r10, r14
    r10 = t36;

    // 0x141905099: mov rdx, r9
    rdx = v4480;

    // 0x1419050a3: adc edx, r11d
    rdx = t37;

    // 0x1419050ac: seta r11b
    r11 = t38;

    // 0x1419050b8: sete dil
    rdi = t39;

    // 0x1419050bc: and edi, eax
    rdi = t40;

    // 0x1419050be: or edi, r11d
    rdi = t41;

    // 0x1419050c1: add edi, edx
    rdi = t42;

    // 0x1419050cd: and r10, rax
    r10 = t43;

    // 0x1419050d0: shl rdi, 0x2c
    rdi = t44;

    // 0x1419050d4: or r10, rdi
    r10 = t45;

    // 0x1419050d7: mov r14, rbx
    r14 = v4368;

    // 0x1419050da: mov r9, rbx
    r9 = v4368;

    // 0x1419050dd: sub r9, r10
    r9 = t46;

    // 0x1419050e0: imul r9, r13
    r9 = v4697;

    // 0x1419050fd: mov ecx, r8d
    rcx = t47;

    // 0x141905100: and cl, sil
    rcx = t48;

    // 0x141905103: lea edx, [r8 + rsi]
    rdx = t49;

    // 0x141905107: mov ebx, edx
    rbx = t49;

    // 0x141905109: lea eax, [rcx + rcx]
    rax = t50;

    // 0x14190510c: sub dl, al
    rdx = t51;

    // 0x141905114: and bl, 0x1f
    rbx = t52;

    // 0x141905117: shr r8b, 5
    r8 = t53;

    // 0x14190511f: shr cl, 4
    rcx = t48;

    // 0x141905128: and dl, 0x1f
    rdx = t54;

    // 0x14190512d: sbb sil, cl
    rsi = t55;

    // 0x141905130: shl sil, 5
    rsi = t56;

    // 0x141905134: or sil, dl
    rsi = t57;

    // 0x141905137: mov r11, qword ptr [rbp - 0x30]
    r11 = v2792;

    // 0x14190513b: mov rdx, r11
    rdx = v4842;

    // 0x14190514f: mov r14, qword ptr [rbp - 0x28]
    r14 = v2807;

    // 0x14190518a: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4098;

    // 0x14190518e: mov r12, rdi
    r12 = v4923;

    // 0x141905191: xor r12, rbx
    r12 = t58;

    // 0x141905194: imul r12, rbx
    r12 = t59;

    // 0x141905198: mov rcx, r12
    rcx = v4934;

    // 0x14190519b: shr rcx, 0x3c
    rcx = t60;

    // 0x14190519f: mov r8, r12
    r8 = v4934;

    // 0x1419051a2: shr r8, 0x20
    r8 = t61;

    // 0x1419051a6: shr r8, cl
    r8 = t62;

    // 0x1419051ba: xor r8, r12
    r8 = t63;

    // 0x1419051bd: imul r8, rbx
    r8 = t64;

    // 0x1419051cb: mov rbx, rdi
    rbx = v4923;

    // 0x1419051ce: xor rbx, r11
    rbx = t65;

    // 0x1419051d1: imul rbx, r11
    rbx = t66;

    // 0x1419051d5: mov rcx, rbx
    rcx = v5006;

    // 0x1419051d8: shr rcx, 0x3c
    rcx = t67;

    // 0x1419051dc: mov r12, rbx
    r12 = v5006;

    // 0x1419051df: shr r12, 0x20
    r12 = t68;

    // 0x1419051e3: shr r12, cl
    r12 = t69;

    // 0x1419051e6: xor r12, rbx
    r12 = t70;

    // 0x1419051e9: imul r12, r11
    r12 = t71;

    // 0x1419051ff: mov r14, rax
    r14 = v5052;

    // 0x141905228: xor r12, r8
    r12 = t72;

    // 0x141905237: xor r11, r12
    r11 = t73;

    // 0x14190523a: setne al
    rax = t74;

    // 0x14190524b: mov rdx, rdi
    rdx = v4923;

    // 0x14190524e: xor rdx, r12
    rdx = t75;

    // 0x141905251: imul rdx, r12
    rdx = t76;

    // 0x141905255: mov rcx, rdx
    rcx = v5150;

    // 0x141905258: shr rcx, 0x3c
    rcx = t77;

    // 0x14190525c: mov rax, rdx
    rax = v5150;

    // 0x14190525f: shr rax, 0x20
    rax = t78;

    // 0x141905263: shr rax, cl
    rax = t79;

    // 0x14190526a: xor rax, rdx
    rax = t80;

    // 0x14190526d: imul rax, r12
    rax = t81;

    // 0x141905271: mov r10, r8
    r10 = v4991;

    // 0x141905278: xor rax, r8
    rax = t82;

    // 0x141905287: xor rcx, rax
    rcx = t83;

    // 0x14190528a: setne dl
    rdx = t84;

    // 0x141905296: or rcx, r11
    rcx = t85;

    // 0x141905299: sete al
    rax = t86;

    // 0x14190529c: mov r9d, eax
    r9 = t87;

    // 0x1419052af: xor rdi, rax
    rdi = t88;

    // 0x1419052b2: imul rdi, rax
    rdi = t89;

    // 0x1419052b6: mov rcx, rdi
    rcx = v5278;

    // 0x1419052b9: shr rcx, 0x3c
    rcx = t90;

    // 0x1419052bd: mov rsi, rdi
    rsi = v5278;

    // 0x1419052c0: shr rsi, 0x20
    rsi = t91;

    // 0x1419052c4: shr rsi, cl
    rsi = t92;

    // 0x1419052d7: xor rsi, rdi
    rsi = t93;

    // 0x1419052da: imul rsi, rax
    rsi = t94;

    // 0x1419052de: xor rsi, r10
    rsi = t95;

    // 0x1419052f0: setne cl
    rcx = t96;

    // 0x1419052ff: sete al
    rax = t97;

    // 0x141905308: mov ecx, r9d
    rcx = t87;

    // 0x14190530b: and ecx, eax
    rcx = t98;

    // 0x141905311: mov rax, rcx
    rax = v5384;

    // 0x141905314: imul rax, qword ptr [rbp - 0x60]
    rax = t99;

    // 0x141905319: add rax, r15
    rax = t100;

    // 0x14190531c: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2865;

    // 0x141905323: imul rax, r10
    rax = v5408;

    // 0x141905331: mov r11, qword ptr [rbp - 0x28]
    r11 = v2807;

    // 0x141905338: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4846;

    // 0x14190533f: sub rcx, rax
    rcx = t101;

    // 0x14190534c: add rdx, rcx
    rdx = t102;

    // 0x14190535f: add r8, rax
    r8 = t103;

    // 0x141905362: sub rcx, rax
    rcx = t104;

    // 0x141905365: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4019;

    // 0x141905369: imul rdx, rdi
    rdx = v5453;

    // 0x14190536d: add r8, rdx
    r8 = t105;

    // 0x141905370: mov r9, r8
    r9 = v5500;

    // 0x141905373: sub rcx, rdx
    rcx = t106;

    // 0x141905380: add rax, rcx
    rax = t107;

    // 0x1419053ad: imul rsi, rdi
    rsi = v5556;

    // 0x1419053b1: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3944;

    // 0x1419053b8: sub rdx, rcx
    rdx = t108;

    // 0x1419053bb: mov r8, qword ptr [rbp - 0x20]
    r8 = v3892;

    // 0x1419053bf: sub rdx, rsi
    rdx = t109;

    // 0x1419053c2: sub rdx, r8
    rdx = t110;

    // 0x1419053cf: add rdi, rdx
    rdi = t111;

    // 0x1419053e5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2999;

    // 0x1419053ed: add rdx, rdi
    rdx = v5624;

    // 0x141905402: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3879;

    // 0x141905409: mov rdx, r9
    rdx = v5663;

    // 0x14190540c: xor rdx, rsi
    rdx = t112;

    // 0x14190540f: imul rdx, rsi
    rdx = t113;

    // 0x141905413: mov rcx, rdx
    rcx = v5674;

    // 0x141905416: shr rcx, 0x3c
    rcx = t114;

    // 0x14190541a: mov rax, rdx
    rax = v5674;

    // 0x14190541d: shr rax, 0x20
    rax = t115;

    // 0x141905421: shr rax, cl
    rax = t116;

    // 0x141905424: xor rax, rdx
    rax = t117;

    // 0x141905431: mov r8, r9
    r8 = v5663;

    // 0x141905434: xor r8, rdi
    r8 = t118;

    // 0x141905437: imul r8, rdi
    r8 = t119;

    // 0x14190543b: mov rcx, r8
    rcx = v5721;

    // 0x14190543e: shr rcx, 0x3c
    rcx = t120;

    // 0x141905442: mov rdx, r8
    rdx = v5721;

    // 0x141905445: shr rdx, 0x20
    rdx = t121;

    // 0x141905449: shr rdx, cl
    rdx = t122;

    // 0x14190544c: imul rax, rsi
    rax = t123;

    // 0x141905450: xor rdx, r8
    rdx = t124;

    // 0x141905453: imul rdx, rdi
    rdx = t125;

    // 0x141905457: xor rax, rdx
    rax = t126;

    // 0x141905464: mov rdi, r9
    rdi = v5663;

    // 0x141905467: xor rdi, rsi
    rdi = t127;

    // 0x14190546a: imul rdi, rsi
    rdi = t128;

    // 0x14190546e: mov rcx, rdi
    rcx = v5783;

    // 0x141905471: shr rcx, 0x3c
    rcx = t129;

    // 0x141905475: mov r8, rdi
    r8 = v5783;

    // 0x141905478: shr r8, 0x20
    r8 = t130;

    // 0x14190547c: shr r8, cl
    r8 = t131;

    // 0x141905489: add r13, rax
    r13 = t132;

    // 0x14190548c: xor r8, rdi
    r8 = t133;

    // 0x14190548f: imul r8, rsi
    r8 = t134;

    // 0x141905493: xor r8, rdx
    r8 = t135;

    // 0x1419054a3: sete r8b
    r8 = t136;

    // 0x1419054b5: mov rsi, r9
    rsi = v5663;

    // 0x1419054b8: xor rsi, rax
    rsi = t137;

    // 0x1419054bb: imul rsi, rax
    rsi = t138;

    // 0x1419054bf: mov rcx, rsi
    rcx = v5867;

    // 0x1419054c2: shr rcx, 0x3c
    rcx = t139;

    // 0x1419054c6: mov rdi, rsi
    rdi = v5867;

    // 0x1419054c9: shr rdi, 0x20
    rdi = t140;

    // 0x1419054cd: shr rdi, cl
    rdi = t141;

    // 0x1419054d0: xor rdi, rsi
    rdi = t142;

    // 0x1419054d3: imul rdi, rax
    rdi = t143;

    // 0x1419054d7: xor rdi, rdx
    rdi = t144;

    // 0x1419054e9: sete cl
    rcx = t145;

    // 0x1419054ec: mov ebx, ecx
    rbx = t146;

    // 0x1419054fb: mov rsi, r9
    rsi = v5663;

    // 0x1419054fe: xor rsi, rax
    rsi = t147;

    // 0x141905501: imul rsi, rax
    rsi = t148;

    // 0x141905505: mov rcx, rsi
    rcx = v5954;

    // 0x141905508: shr rcx, 0x3c
    rcx = t149;

    // 0x14190550c: mov rdi, rsi
    rdi = v5954;

    // 0x14190550f: shr rdi, 0x20
    rdi = t150;

    // 0x141905513: shr rdi, cl
    rdi = t151;

    // 0x141905516: xor rdi, rsi
    rdi = t152;

    // 0x141905519: imul rdi, rax
    rdi = t153;

    // 0x14190551d: xor rdi, rdx
    rdi = t154;

    // 0x141905520: mov eax, ebx
    rax = t146;

    // 0x141905522: and al, r8b
    rax = t155;

    // 0x141905534: sete dl
    rdx = t156;

    // 0x141905537: mov r15d, edx
    r15 = t157;

    // 0x14190554a: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4437;

    // 0x14190554e: mov rsi, rbx
    rsi = v6041;

    // 0x141905551: xor rsi, rdx
    rsi = v6039;

    // 0x141905558: mov rcx, rsi
    rcx = v6052;

    // 0x14190555f: mov rdi, rsi
    rdi = v6052;

    // 0x141905573: mov r9, rbx
    r9 = v6041;

    // 0x141905576: xor r9, r8
    r9 = v6081;

    // 0x14190557d: mov rcx, r9
    rcx = v6092;

    // 0x141905584: mov r14, r9
    r14 = v6092;

    // 0x14190559c: movzx eax, al
    rax = t158;

    // 0x14190559f: and eax, r15d
    rax = t159;

    // 0x1419055a6: imul r13, rax
    r13 = t160;

    // 0x1419055cc: mov rdx, rbx
    rdx = v6041;

    // 0x1419055cf: xor rdx, rax
    rdx = v6193;

    // 0x1419055d6: mov rcx, rdx
    rcx = v6204;

    // 0x1419055dd: mov rsi, rdx
    rsi = v6204;

    // 0x141905610: mov rsi, rbx
    rsi = v6041;

    // 0x141905613: xor rsi, rax
    rsi = v6267;

    // 0x14190561a: mov rcx, rsi
    rcx = v6278;

    // 0x141905621: mov rdx, rsi
    rdx = v6278;

    // 0x141905658: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4098;

    // 0x14190565c: xor rsi, rdx
    rsi = t161;

    // 0x14190565f: imul rsi, rdx
    rsi = t162;

    // 0x141905663: mov rcx, rsi
    rcx = v6361;

    // 0x141905666: shr rcx, 0x3c
    rcx = t163;

    // 0x14190566a: mov r8, rsi
    r8 = v6361;

    // 0x14190566d: shr r8, 0x20
    r8 = t164;

    // 0x141905671: shr r8, cl
    r8 = t165;

    // 0x141905674: xor r8, rsi
    r8 = t166;

    // 0x141905677: imul r8, rdx
    r8 = t167;

    // 0x14190567b: xor r8, qword ptr [rbp - 0x40]
    r8 = t168;

    // 0x141905684: mov rax, r10
    rax = v5416;

    // 0x141905693: sub rbx, r13
    rbx = t169;

    // 0x141905696: imul rbx, rcx
    rbx = v6428;

    // 0x14190569a: mov r12, rcx
    r12 = v6419;

    // 0x14190569d: lea r10, [rbx + r13]
    r10 = t170;

    // 0x1419056a1: sub r8, r10
    r8 = t171;

    // 0x1419056ae: add r15, r8
    r15 = t172;

    // 0x1419056b1: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5384;

    // 0x1419056b5: and ecx, eax
    rcx = t173;

    // 0x1419056bb: imul r15, rcx
    r15 = t174;

    // 0x1419056c2: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4019;

    // 0x1419056cc: add r10, r15
    r10 = t175;

    // 0x1419056d9: sub r9, r10
    r9 = t176;

    // 0x1419056dc: imul r9, rax
    r9 = v6519;

    // 0x1419056e0: mov rax, qword ptr [rbp - 0x138]
    rax = v3241;

    // 0x1419056f8: mov r11, qword ptr [rbp - 0x88]
    r11 = v3415;

    // 0x1419056ff: mov r8, r11
    r8 = v6544;

    // 0x141905702: xor r8, rax
    r8 = v6542;

    // 0x141905709: mov rcx, r8
    rcx = v6555;

    // 0x141905710: mov rsi, r8
    rsi = v6555;

    // 0x14190572c: mov rcx, rsi
    rcx = v6595;

    // 0x14190572f: sub rcx, r10
    rcx = t177;

    // 0x141905732: sub rcx, r9
    rcx = t178;

    // 0x14190573f: add rsi, rcx
    rsi = t179;

    // 0x141905742: mov rax, rdi
    rax = v6489;

    // 0x14190574a: mov rax, qword ptr [rbp - 0x38]
    rax = v3345;

    // 0x141905758: lea r8, [r9 + rsi]
    r8 = v6527;

    // 0x141905766: sub rdi, r10
    rdi = t180;

    // 0x141905769: sub rdi, r8
    rdi = t181;

    // 0x141905776: xor r11, r14
    r11 = v6696;

    // 0x14190577d: mov rcx, r11
    rcx = v6705;

    // 0x141905784: mov rax, r11
    rax = v6705;

    // 0x14190579c: sub rax, r10
    rax = t182;

    // 0x14190579f: sub rax, r9
    rax = t183;

    // 0x1419057a2: sub rax, rsi
    rax = v6760;

    // 0x1419057a5: mov r10, qword ptr [rbp - 0x90]
    r10 = v3734;

    // 0x1419057b0: sub rax, rdi
    rax = v6768;

    // 0x1419057bd: add rcx, rax
    rcx = t184;

    // 0x1419057c0: add r13, qword ptr [rbp - 0xf0]
    r13 = t185;

    // 0x1419057c7: add r13, rbx
    r13 = t186;

    // 0x1419057ca: add r13, r15
    r13 = t187;

    // 0x1419057cd: add r13, r8
    r13 = t188;

    // 0x1419057d0: add r13, rdi
    r13 = v6824;

    // 0x1419057e5: add r13, rax
    r13 = t189;

    // 0x1419057e8: add r13, rcx
    r13 = v6846;

    // 0x1419057f9: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2807;

    // 0x14190581b: mov r9, r12
    r9 = v6440;

    // 0x141905822: imul rax, r12
    rax = v6902;

    // 0x141905826: mov rsi, rax
    rsi = v6917;

    // 0x141905829: mov r12, qword ptr [rbp - 0x118]
    r12 = v3840;

    // 0x141905830: sub rsi, r12
    rsi = t190;

    // 0x141905833: add rcx, rsi
    rcx = t191;

    // 0x141905836: imul rcx, qword ptr [rbp - 0x10]
    rcx = t192;

    // 0x141905845: imul rdx, r12
    rdx = t193;

    // 0x141905849: sub rax, rcx
    rax = t194;

    // 0x14190584c: add rax, rdx
    rax = t195;

    // 0x14190584f: sub rsi, rcx
    rsi = t196;

    // 0x141905852: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3866;

    // 0x141905859: lea rdx, [rsi + r13]
    rdx = t197;

    // 0x14190585d: mov r11, qword ptr [rbp - 0x40]
    r11 = v6491;

    // 0x141905861: imul rdx, r11
    rdx = v6977;

    // 0x141905865: sub rax, rdx
    rax = t198;

    // 0x141905868: mov r14, qword ptr [rbp - 0x38]
    r14 = v6654;

    // 0x14190587d: add rdi, rsi
    rdi = t199;

    // 0x141905880: sub rsi, rdx
    rsi = t200;

    // 0x141905883: sub rsi, rax
    rsi = v7016;

    // 0x141905890: add r8, rsi
    r8 = t201;

    // 0x141905897: sub rdi, rdx
    rdi = t202;

    // 0x14190589a: sub rdi, rax
    rdi = v7046;

    // 0x14190589d: sub rdi, r8
    rdi = v7054;

    // 0x1419058aa: add rsi, rdi
    rsi = t203;

    // 0x1419058b7: imul r15, r9
    r15 = v7080;

    // 0x1419058bb: add r15, r12
    r15 = t204;

    // 0x1419058be: add r15, rcx
    r15 = t205;

    // 0x1419058c1: add r15, rdx
    r15 = t206;

    // 0x1419058c4: add r15, rax
    r15 = v7102;

    // 0x1419058c7: add r15, r8
    r15 = v7110;

    // 0x1419058ca: mov r8, qword ptr [rbp - 0x98]
    r8 = v3716;

    // 0x1419058d5: add r15, rsi
    r15 = v7118;

    // 0x1419058e5: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3853;

    // 0x1419058ec: sub rdx, rax
    rdx = t207;

    // 0x1419058f9: add rcx, rdx
    rcx = t208;

    // 0x1419058fc: mov r12, qword ptr [rbp - 0x108]
    r12 = v5357;

    // 0x141905903: or r12, qword ptr [rbp - 0x110]
    r12 = t209;

    // 0x14190590a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2835;

    // 0x14190590e: mov rdi, r11
    rdi = v6979;

    // 0x141905911: or rdx, r11
    rdx = v6979;

    // 0x141905914: mov r9, qword ptr [rbp - 0x80]
    r9 = v5126;

    // 0x141905918: or r9, rdx
    r9 = t210;

    // 0x14190591b: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3749;

    // 0x141905922: or rdx, r12
    rdx = v7171;

    // 0x141905925: or r12, r9
    r12 = t211;

    // 0x141905928: or r9, r14
    r9 = v7191;

    // 0x14190592b: or r9, rdx
    r9 = t212;

    // 0x14190593f: imul rcx, r9
    rcx = t213;

    // 0x141905943: add rdx, rcx
    rdx = t214;

    // 0x141905958: imul rdx, r13
    rdx = t215;

    // 0x14190595c: or r12, r14
    r12 = v7207;

    // 0x14190595f: mov r11, r14
    r11 = v6993;

    // 0x141905962: imul r12, r13
    r12 = t216;

    // 0x141905970: mov rax, r12
    rax = v7289;

    // 0x141905973: imul rax, rsi
    rax = t217;

    // 0x141905977: add rax, rdx
    rax = t218;

    // 0x14190597a: imul r12, rcx
    r12 = t219;

    // 0x141905988: imul rcx, r13
    rcx = t220;

    // 0x14190598c: imul r13, rsi
    r13 = t221;

    // 0x141905990: add rcx, r12
    rcx = t222;

    // 0x141905993: add r13, r12
    r13 = t223;

    // 0x14190599a: add rax, rcx
    rax = v7301;

    // 0x14190599d: sub r13, rcx
    r13 = v7331;

    // 0x1419059a4: mov r14, r8
    r14 = v7126;

    // 0x1419059a7: add r13, rax
    r13 = v7343;

    // 0x1419059b1: mov eax, dword ptr [rbp - 0xb4]
    rax = t224;

    // 0x1419059b7: and al, byte ptr [rbp - 4]
    rax = t225;

    // 0x1419059ba: movzx eax, al
    rax = t226;

    // 0x1419059bd: mov r8d, dword ptr [rbp - 0x60]
    r8 = t227;

    // 0x1419059c1: and r8d, eax
    r8 = t228;

    // 0x1419059cd: mov r10, rbx
    r10 = v6875;

    // 0x1419059d3: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2999;

    // 0x1419059e6: mov edx, dword ptr [rbp - 0xb8]
    rdx = t229;

    // 0x1419059ec: and dl, byte ptr [rbp - 0xbc]
    rdx = t230;

    // 0x1419059fe: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2865;

    // 0x141905a08: movzx edx, dl
    rdx = t231;

    // 0x141905a0b: and edx, r9d
    rdx = t232;

    // 0x141905a10: mov rbx, rdi
    rbx = v7180;

    // 0x141905a13: or eax, r8d
    rax = t233;

    // 0x141905a16: or eax, r11d
    rax = t233;

    // 0x141905a19: or eax, esi
    rax = t233;

    // 0x141905a1b: or eax, edx
    rax = t234;

    // 0x141905a1d: or eax, ecx
    rax = t235;

    // 0x141905a29: imul rcx, rax
    rcx = t236;

    // 0x141905a37: mul rdx
    rax = t237;
    rdx = t238;

    // 0x141905a3a: add rdx, rcx
    rdx = t239;

    // 0x141905a47: add rax, rcx
    rax = t240;

    // 0x141905a54: adc rsi, rdx
    rsi = t241;

    // 0x141905a57: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3905;

    // 0x141905a62: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3918;

    // 0x141905a76: mov r12, qword ptr [rbp - 0xa0]
    r12 = v4711;

    // 0x141905a8a: add rdx, rdi
    rdx = v7594;

    // 0x141905a8d: add rdx, rsi
    rdx = v7588;

    // 0x141905aa8: mov rax, qword ptr [rbp - 0x78]
    rax = v4098;

    // 0x141905aac: mov r10, rax
    r10 = v7666;

    // 0x141905aaf: xor r10, r8
    r10 = t242;

    // 0x141905ab2: imul r10, r8
    r10 = t243;

    // 0x141905ab6: mov rcx, r10
    rcx = v7677;

    // 0x141905ab9: shr rcx, 0x3c
    rcx = t244;

    // 0x141905abd: mov rsi, r10
    rsi = v7677;

    // 0x141905ac0: shr rsi, 0x20
    rsi = t245;

    // 0x141905ac4: shr rsi, cl
    rsi = t246;

    // 0x141905ac7: xor r10d, esi
    r10 = t247;

    // 0x141905ad4: xor rax, rsi
    rax = t248;

    // 0x141905ad7: imul rax, rsi
    rax = t249;

    // 0x141905adb: mov rcx, rax
    rcx = v7723;

    // 0x141905ade: shr rcx, 0x3c
    rcx = t250;

    // 0x141905ae2: mov r11, rax
    r11 = v7723;

    // 0x141905ae5: shr r11, 0x20
    r11 = t251;

    // 0x141905ae9: shr r11, cl
    r11 = t252;

    // 0x141905aec: imul r8d, r10d
    r8 = t253;

    // 0x141905af0: xor eax, r11d
    rax = t254;

    // 0x141905af3: imul esi, eax
    rsi = t255;

    // 0x141905af6: xor esi, r8d
    rsi = t256;

    // 0x141905af9: mov r11, qword ptr [rbp - 0x88]
    r11 = v3415;

    // 0x141905b00: sub r9, r11
    r9 = v7660;

    // 0x141905b08: xor sil, 0x27
    rsi = t257;

    // 0x141905b0c: add sil, 0xb6
    rsi = t258;

    // 0x141905b10: mov ecx, esi
    rcx = t259;

    // 0x141905b19: sub r12, rcx
    r12 = v7810;

    // 0x141905b1c: mov r13, qword ptr [rbp - 0x10]
    r13 = v6465;

    // 0x141905b24: add r9, r12
    r9 = v7829;

    // 0x141905b35: sub rsi, r9
    rsi = v7843;

    // 0x141905b47: sub r8, r9
    r8 = v7857;

    // 0x141905b4a: mov rax, qword ptr [rbp - 0x120]
    rax = v5074;

    // 0x141905b51: sub rax, r9
    rax = v7869;

    // 0x141905b5b: sub rsi, r9
    rsi = v7847;

    // 0x141905b5e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6654;

    // 0x141905b66: sub r8, r11
    r8 = v7861;

    // 0x141905b69: sub r8, r9
    r8 = v7905;

    // 0x141905b6c: sub r8, rsi
    r8 = v7913;

    // 0x141905b7c: sub rax, r11
    rax = v7871;

    // 0x141905b86: mov r8, r12
    r8 = v7829;

    // 0x141905b89: add r8, rcx
    r8 = v7817;

    // 0x141905b8c: sub rax, r9
    rax = v7947;

    // 0x141905b8f: add r8, r9
    r8 = v7887;

    // 0x141905b92: sub rax, rsi
    rax = v7965;

    // 0x141905b95: add r8, rsi
    r8 = v7901;

    // 0x141905ba0: sub rax, r10
    rax = v7981;

    // 0x141905ba3: add r8, r10
    r8 = v7997;

    // 0x141905baa: add r8, rax
    r8 = v8017;

    // 0x141905bbe: mov rax, qword ptr [rbp - 0x28]
    rax = v2807;

    // 0x141905bcf: or rsi, rdi
    rsi = v7899;

    // 0x141905bd2: or rsi, qword ptr [rbp - 0xb0]
    rsi = v3769;

    // 0x141905bdc: mov rax, qword ptr [rbp - 0x168]
    rax = v3931;

    // 0x141905be3: sub rax, rcx
    rax = v8080;

    // 0x141905bea: add rsi, rcx
    rsi = v8078;

    // 0x141905bed: mov r9, qword ptr [rbp - 0x30]
    r9 = v2792;

    // 0x141905bf1: mov rax, qword ptr [rbp - 0xe0]
    rax = v3944;

    // 0x141905bf8: sub rax, r9
    rax = t260;

    // 0x141905bfb: sub rax, r8
    rax = t261;

    // 0x141905c08: add rbx, rax
    rbx = t262;

    // 0x141905c0b: imul rbx, qword ptr [rbp - 0x80]
    rbx = t263;

    // 0x141905c2a: mov rax, qword ptr [rbp - 0xd8]
    rax = v3879;

    // 0x141905c31: mov r8, rax
    r8 = v8156;

    // 0x141905c34: and r8, r9
    r8 = t264;

    // 0x141905c37: add r8, r8
    r8 = t265;

    // 0x141905c3a: add r9, rax
    r9 = t266;

    // 0x141905c3d: mov r10, r9
    r10 = v8175;

    // 0x141905c40: sub r9, r8
    r9 = t267;

    // 0x141905c4d: mov r11, rax
    r11 = v8156;

    // 0x141905c50: and r11, r8
    r11 = t268;

    // 0x141905c53: and r10, r8
    r10 = t269;

    // 0x141905c56: and r9, r8
    r9 = t270;

    // 0x141905c59: add rbx, rcx
    rbx = t271;

    // 0x141905c5c: mov rdi, qword ptr [rbp - 0x170]
    rdi = v3957;

    // 0x141905c63: sub rcx, rdi
    rcx = t272;

    // 0x141905c66: mov r12, r13
    r12 = v7827;

    // 0x141905c69: imul rcx, r13
    rcx = t273;

    // 0x141905c6d: mov r8, rax
    r8 = v8156;

    // 0x141905c70: shr r8, 0x24
    r8 = t274;

    // 0x141905c74: shr rax, 0x23
    rax = t275;

    // 0x141905c78: and eax, 0x6e97364
    rax = t276;

    // 0x141905c83: seta r14b
    r14 = t277;

    // 0x141905c87: or r14d, eax
    r14 = t278;

    // 0x141905c8d: mov r11, qword ptr [rbp - 0x160]
    r11 = v2673;

    // 0x141905c94: mov r13, qword ptr [rbp - 0x48]
    r13 = v6854;

    // 0x141905c9f: mov rax, qword ptr [rbp - 0x58]
    rax = v7253;

    // 0x141905ca7: mov rax, qword ptr [rbp - 0xa8]
    rax = v7365;

    // 0x141905cb9: mov rax, qword ptr [rbp - 0x18]
    rax = v7626;

    // 0x141905cc4: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3812;

    // 0x141905cd2: mov rax, qword ptr [rbp - 0xa0]
    rax = v8021;

    // 0x141905cee: adc r8d, 0
    r8 = t279;

    // 0x141905cf2: sub r8d, r14d
    r8 = t280;

    // 0x141905cf5: add r8d, 0x374b9b2
    r8 = t281;

    // 0x141905cfc: shl r8, 0x24
    r8 = t282;

    // 0x141905d00: sub r9, rdi
    r9 = t283;

    // 0x141905d03: add r9, r8
    r9 = t284;

    // 0x141905d06: sub r9, rcx
    r9 = t285;

    // 0x141905d09: mov r8, qword ptr [rbp - 0x40]
    r8 = v6491;

    // 0x141905d0d: imul r9, r8
    r9 = v8473;

    // 0x141905d11: add r9, rcx
    r9 = t286;

    // 0x141905d14: add rdi, r9
    rdi = t287;

    // 0x141905d17: mov rax, qword ptr [rbp - 0xe8]
    rax = v3749;

    // 0x141905d1e: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6654;

    // 0x141905d22: or rax, rdx
    rax = v8505;

    // 0x141905d25: neg r9
    r9 = t288;

    // 0x141905d2c: add r9, rdi
    r9 = v8495;

    // 0x141905d4e: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6440;

    // 0x141905d52: imul rcx, rsi
    rcx = v8555;

    // 0x141905d5d: mov r9, rdx
    r9 = v8505;

    // 0x141905d60: sub rcx, rax
    rcx = v8559;

    // 0x141905d7a: imul rcx, rsi
    rcx = v8595;

    // 0x141905d85: add rcx, rax
    rcx = v8601;

    // 0x141905d95: mov r10, qword ptr [rbp - 0x90]
    r10 = v3734;

    // 0x141905da0: add rax, rdx
    rax = v8619;

    // 0x141905db4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6148;

    // 0x141905db8: imul rax, rcx
    rax = t289;

    // 0x141905dc6: imul rdx, rcx
    rdx = t290;

    // 0x141905dd4: add rcx, rdx
    rcx = t291;

    // 0x141905dd7: add rcx, 0x824bc
    rcx = t292;

    // 0x141905dde: imul rcx, rsi
    rcx = v8676;

    // 0x141905de2: sub rdx, rcx
    rdx = t293;

    // 0x141905def: add rsi, rdx
    rsi = t294;

    // 0x141905df2: imul rsi, r12
    rsi = t295;

    // 0x141905df6: sub rdx, rsi
    rdx = t296;

    // 0x141905e03: add rdi, rdx
    rdi = t297;

    // 0x141905e06: imul rdi, r8
    rdi = v8720;

    // 0x141905e0a: sub rdx, rdi
    rdx = t298;

    // 0x141905e17: add r8, rdx
    r8 = t299;

    // 0x141905e1e: sub rdx, r8
    rdx = v8732;

    // 0x141905e2b: add r9, rdx
    r9 = t300;

    // 0x141905e32: sub rdx, r9
    rdx = v8754;

    // 0x141905e3f: add r10, rdx
    r10 = t301;

    // 0x141905e4a: add rax, qword ptr [rbp - 0x20]
    rax = t302;

    // 0x141905e4e: add rax, rcx
    rax = t303;

    // 0x141905e51: add rax, rsi
    rax = t304;

    // 0x141905e54: add rax, rdi
    rax = t305;

    // 0x141905e57: add rax, r8
    rax = v8822;

    // 0x141905e5a: add rax, r9
    rax = v8830;

    // 0x141905e5d: add rax, r10
    rax = v8838;

    // 0x141905e6a: add rcx, rax
    rcx = t306;

    // 0x141905e6d: add rcx, r13
    rcx = t307;

    // 0x141905e70: mov r12, r11
    r12 = v8299;

    // 0x141905e7a: pop rbp
    rbp = v2057;

    // 0x1403a6ac7: mov rsp, r12
    rsp = v8872;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7132;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8325;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8338;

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
    r9 = v8375;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8388;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8094;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8218;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8526;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000fc4a: mov rax, rcx
    rax = v8900;

    // 0x14000fc4d: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000fc57: mov r9, rdx
    r9 = v8956;

    // 0x14000fc5a: imul r9, r8
    r9 = t308;

    // 0x14000fc5e: mov r10, r9
    r10 = v9016;

    // 0x14000fc61: shr r10, 0x20
    r10 = t309;

    // 0x14000fc65: mov rcx, r9
    rcx = v9016;

    // 0x14000fc68: shr rcx, 0x3c
    rcx = t310;

    // 0x14000fc6c: shr r10, cl
    r10 = t311;

    // 0x14000fc6f: xor r10, r9
    r10 = t312;

    // 0x14000fc72: imul r10, r8
    r10 = t313;

    // 0x14000fc76: xor r10, rdx
    r10 = t314;

    // 0x14000fc79: mov bl, byte ptr [rax + 8]
    rbx = t315;

    // 0x14000fc7c: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14000fc8f: imul rax, r10
    rax = t316;

    // 0x14000fc9d: xor rcx, rdx
    rcx = t317;

    // 0x14000fca0: xor rcx, rax
    rcx = t318;

    // 0x14000fcad: imul rax, r10
    rax = t319;

    // 0x14000fcb8: sub rdx, rax
    rdx = t320;

    // 0x14000fcbb: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t321;
    *(uint8_t*)0x7fff001fee4e = t322;
    *(uint8_t*)0x7fff001fee4d = t323;
    *(uint8_t*)0x7fff001fee4c = t324;
    *(uint8_t*)0x7fff001fee4b = t325;
    *(uint8_t*)0x7fff001fee4a = t326;
    *(uint8_t*)0x7fff001fee49 = t327;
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
    *(uint8_t*)0x7fff001fee77 = t328;
    *(uint8_t*)0x7fff001fee76 = t329;
    *(uint8_t*)0x7fff001fee75 = t330;
    *(uint8_t*)0x7fff001fee74 = t331;
    *(uint8_t*)0x7fff001fee73 = t332;
    *(uint8_t*)0x7fff001fee72 = t333;
    *(uint8_t*)0x7fff001fee71 = t334;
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
    *(uint8_t*)0x7fff001fee97 = t335;
    *(uint8_t*)0x7fff001fee96 = t336;
    *(uint8_t*)0x7fff001fee95 = t337;
    *(uint8_t*)0x7fff001fee94 = t338;
    *(uint8_t*)0x7fff001fee93 = t339;
    *(uint8_t*)0x7fff001fee92 = t340;
    *(uint8_t*)0x7fff001fee91 = t341;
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
    *(uint8_t*)0x7fff001feecf = t342;
    *(uint8_t*)0x7fff001feece = t343;
    *(uint8_t*)0x7fff001feecd = t344;
    *(uint8_t*)0x7fff001feecc = t345;
    *(uint8_t*)0x7fff001feecb = t346;
    *(uint8_t*)0x7fff001feeca = t347;
    *(uint8_t*)0x7fff001feec9 = t348;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t349;
    *(uint8_t*)0x7fff001fee26 = t350;
    *(uint8_t*)0x7fff001fee25 = t351;
    *(uint8_t*)0x7fff001fee24 = t352;
    *(uint8_t*)0x7fff001fee23 = t353;
    *(uint8_t*)0x7fff001fee22 = t354;
    *(uint8_t*)0x7fff001fee21 = t355;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t356;
    *(uint8_t*)0x7fff001fef2e = t357;
    *(uint8_t*)0x7fff001fef2d = t358;
    *(uint8_t*)0x7fff001fef2c = t359;
    *(uint8_t*)0x7fff001fef2b = t360;
    *(uint8_t*)0x7fff001fef2a = t361;
    *(uint8_t*)0x7fff001fef29 = t362;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t363;
    *(uint8_t*)0x7fff001fef3e = t364;
    *(uint8_t*)0x7fff001fef3d = t365;
    *(uint8_t*)0x7fff001fef3c = t366;
    *(uint8_t*)0x7fff001fef3b = t367;
    *(uint8_t*)0x7fff001fef3a = t368;
    *(uint8_t*)0x7fff001fef39 = t369;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t370;
    *(uint8_t*)0x7fff001fef46 = t371;
    *(uint8_t*)0x7fff001fef45 = t372;
    *(uint8_t*)0x7fff001fef44 = t373;
    *(uint8_t*)0x7fff001fef43 = t374;
    *(uint8_t*)0x7fff001fef42 = t375;
    *(uint8_t*)0x7fff001fef41 = t376;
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
    *(uint8_t*)0x7fff001fef67 = t377;
    *(uint8_t*)0x7fff001fef66 = t378;
    *(uint8_t*)0x7fff001fef65 = t379;
    *(uint8_t*)0x7fff001fef64 = t380;
    *(uint8_t*)0x7fff001fef63 = t381;
    *(uint8_t*)0x7fff001fef62 = t382;
    *(uint8_t*)0x7fff001fef61 = t383;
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
    *(uint8_t*)0x7fff001fef97 = t384;
    *(uint8_t*)0x7fff001fef96 = t385;
    *(uint8_t*)0x7fff001fef95 = t386;
    *(uint8_t*)0x7fff001fef94 = t387;
    *(uint8_t*)0x7fff001fef93 = t388;
    *(uint8_t*)0x7fff001fef92 = t389;
    *(uint8_t*)0x7fff001fef91 = t390;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t391;
    *(uint8_t*)0x7fff001fef9e = t392;
    *(uint8_t*)0x7fff001fef9d = t393;
    *(uint8_t*)0x7fff001fef9c = t394;
    *(uint8_t*)0x7fff001fef9b = t395;
    *(uint8_t*)0x7fff001fef9a = t396;
    *(uint8_t*)0x7fff001fef99 = t397;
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
    *(uint8_t*)0x7fff001fefb7 = t398;
    *(uint8_t*)0x7fff001fefb6 = t399;
    *(uint8_t*)0x7fff001fefb5 = t400;
    *(uint8_t*)0x7fff001fefb4 = t401;
    *(uint8_t*)0x7fff001fefb3 = t402;
    *(uint8_t*)0x7fff001fefb2 = t403;
    *(uint8_t*)0x7fff001fefb1 = t404;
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

    // 0x1403aed6b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141feb1a5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141feb1b6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141904ad4: push rbp
    *(uint8_t*)0x7fff001fee37 = t377;
    *(uint8_t*)0x7fff001fee36 = t378;
    *(uint8_t*)0x7fff001fee35 = t379;
    *(uint8_t*)0x7fff001fee34 = t380;
    *(uint8_t*)0x7fff001fee33 = t381;
    *(uint8_t*)0x7fff001fee32 = t382;
    *(uint8_t*)0x7fff001fee31 = t383;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141904ae7: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xf0;
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x141904b14: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x27f91c769b7976f3;

    // 0x141904b1b: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v2835;

    // 0x141904b2b: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x27f91c769b7976f4;

    // 0x141904b35: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2865;

    // 0x141904b46: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2882;

    // 0x141904b73: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1cf03260fab570c9;

    // 0x141904b79: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v2958;

    // 0x141904b8c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf56946ccfaee9730;

    // 0x141904b8f: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x8f;
    *(uint8_t*)0x7fff001fee0e = 0xd4;
    *(uint8_t*)0x7fff001fee0d = 0x30;
    *(uint8_t*)0x7fff001fee0c = 0xd4;
    *(uint8_t*)0x7fff001fee0b = 0xe8;
    *(uint8_t*)0x7fff001fee0a = 0xe3;
    *(uint8_t*)0x7fff001fee09 = 0xf;
    *(uint64_t*)0x7fff001fee08 = v2807;

    // 0x141904b96: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2999;

    // 0x141904c07: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3132;

    // 0x141904c0e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3150;

    // 0x141904c41: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x27;
    *(uint8_t*)0x7fff001fecf6 = 0x8;
    *(uint8_t*)0x7fff001fecf5 = 0x38;
    *(uint8_t*)0x7fff001fecf4 = 0xef;
    *(uint8_t*)0x7fff001fecf3 = 0x83;
    *(uint8_t*)0x7fff001fecf2 = 0x82;
    *(uint8_t*)0x7fff001fecf1 = 0xd8;
    *(uint64_t*)0x7fff001fecf0 = v3101;

    // 0x141904c58: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0xc3;
    *(uint8_t*)0x7fff001fecfe = 0xf9;
    *(uint8_t*)0x7fff001fecfd = 0x6e;
    *(uint8_t*)0x7fff001fecfc = 0xce;
    *(uint8_t*)0x7fff001fecfb = 0x96;
    *(uint8_t*)0x7fff001fecfa = 0x6e;
    *(uint8_t*)0x7fff001fecf9 = 0x70;
    *(uint64_t*)0x7fff001fecf8 = v3241;

    // 0x141904ca4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa2001d50bb55a47;

    // 0x141904caa: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3345;

    // 0x141904d24: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xee5b58ae701fffa4;

    // 0x141904d2b: mov byte ptr [rbp - 5], r8b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x141904d3c: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3415;

    // 0x141904d65: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x26;
    *(uint8_t*)0x7fff001fed06 = 0x3e;
    *(uint8_t*)0x7fff001fed05 = 0x4f;
    *(uint8_t*)0x7fff001fed04 = 0xf4;
    *(uint8_t*)0x7fff001fed03 = 0xc9;
    *(uint8_t*)0x7fff001fed02 = 0xba;
    *(uint8_t*)0x7fff001fed01 = 0x56;
    *(uint64_t*)0x7fff001fed00 = v3407;

    // 0x141904d78: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x212381dc13391f2c;

    // 0x141904d7f: mov dword ptr [rbp - 0xc4], edi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x141904dc3: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x9d589458a753c859;

    // 0x141904dc9: mov dword ptr [rbp - 0xc0], eax
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x141904ddc: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3716;

    // 0x141904de7: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3734;

    // 0x141904df4: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3749;

    // 0x141904e05: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3769;

    // 0x141904e3c: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t405;
    *(uint8_t*)0x7fff001fecbe = t406;
    *(uint8_t*)0x7fff001fecbd = t407;
    *(uint8_t*)0x7fff001fecbc = t408;
    *(uint8_t*)0x7fff001fecbb = t409;
    *(uint8_t*)0x7fff001fecba = t410;
    *(uint8_t*)0x7fff001fecb9 = t411;
    *(uint64_t*)0x7fff001fecb8 = v3812;

    // 0x141904e47: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x72;
    *(uint8_t*)0x7fff001fed46 = 0xe3;
    *(uint8_t*)0x7fff001fed45 = 0x5;
    *(uint8_t*)0x7fff001fed44 = 0xb1;
    *(uint8_t*)0x7fff001fed43 = 0x76;
    *(uint8_t*)0x7fff001fed42 = 0xd2;
    *(uint8_t*)0x7fff001fed41 = 0x3a;
    *(uint64_t*)0x7fff001fed40 = v3827;

    // 0x141904e53: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t412;
    *(uint8_t*)0x7fff001fed1e = t413;
    *(uint8_t*)0x7fff001fed1d = t414;
    *(uint8_t*)0x7fff001fed1c = t415;
    *(uint8_t*)0x7fff001fed1b = t416;
    *(uint8_t*)0x7fff001fed1a = t417;
    *(uint8_t*)0x7fff001fed19 = t418;
    *(uint64_t*)0x7fff001fed18 = v3840;

    // 0x141904e5f: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t419;
    *(uint8_t*)0x7fff001fecee = t420;
    *(uint8_t*)0x7fff001feced = t421;
    *(uint8_t*)0x7fff001fecec = t422;
    *(uint8_t*)0x7fff001feceb = t423;
    *(uint8_t*)0x7fff001fecea = t424;
    *(uint8_t*)0x7fff001fece9 = t425;
    *(uint64_t*)0x7fff001fece8 = v3853;

    // 0x141904e6b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t426;
    *(uint8_t*)0x7fff001fed8e = t427;
    *(uint8_t*)0x7fff001fed8d = t428;
    *(uint8_t*)0x7fff001fed8c = t429;
    *(uint8_t*)0x7fff001fed8b = t430;
    *(uint8_t*)0x7fff001fed8a = t431;
    *(uint8_t*)0x7fff001fed89 = t432;
    *(uint64_t*)0x7fff001fed88 = v3866;

    // 0x141904e7a: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t433;
    *(uint8_t*)0x7fff001fed5e = t434;
    *(uint8_t*)0x7fff001fed5d = t435;
    *(uint8_t*)0x7fff001fed5c = t436;
    *(uint8_t*)0x7fff001fed5b = t437;
    *(uint8_t*)0x7fff001fed5a = t438;
    *(uint8_t*)0x7fff001fed59 = t439;
    *(uint64_t*)0x7fff001fed58 = v3879;

    // 0x141904e89: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x1;
    *(uint8_t*)0x7fff001fee13 = 0x40;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x3d;
    *(uint64_t*)0x7fff001fee10 = v3892;

    // 0x141904e95: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3905;

    // 0x141904ea4: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3918;

    // 0x141904eb3: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t440;
    *(uint8_t*)0x7fff001fecce = t441;
    *(uint8_t*)0x7fff001feccd = t442;
    *(uint8_t*)0x7fff001feccc = t443;
    *(uint8_t*)0x7fff001feccb = t444;
    *(uint8_t*)0x7fff001fecca = t445;
    *(uint8_t*)0x7fff001fecc9 = t446;
    *(uint64_t*)0x7fff001fecc8 = v3931;

    // 0x141904ec2: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t447;
    *(uint8_t*)0x7fff001fed56 = t448;
    *(uint8_t*)0x7fff001fed55 = t449;
    *(uint8_t*)0x7fff001fed54 = t450;
    *(uint8_t*)0x7fff001fed53 = t451;
    *(uint8_t*)0x7fff001fed52 = t452;
    *(uint8_t*)0x7fff001fed51 = t453;
    *(uint64_t*)0x7fff001fed50 = v3944;

    // 0x141904ed1: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t454;
    *(uint8_t*)0x7fff001fecc6 = t455;
    *(uint8_t*)0x7fff001fecc5 = t456;
    *(uint8_t*)0x7fff001fecc4 = t457;
    *(uint8_t*)0x7fff001fecc3 = t458;
    *(uint8_t*)0x7fff001fecc2 = t459;
    *(uint8_t*)0x7fff001fecc1 = t460;
    *(uint64_t*)0x7fff001fecc0 = v3957;

    // 0x141904ee2: movups xmmword ptr [rcx + r13], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x0;

    // 0x141904f04: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x1cf03260fab570ca;

    // 0x141904f0a: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4019;

    // 0x141904f5b: lea r11d, [r8 + rcx]
    *(bytes<0>*)<sym> = t461;

    // 0x141904f62: and r15d, edx
    *(bytes<0>*)<sym> = t462;

    // 0x141904f6a: add r11d, edi
    *(bytes<0>*)<sym> = t463;

    // 0x141904f6d: and r11d, edx
    *(bytes<0>*)<sym> = t464;

    // 0x141904f86: cmp r14d, r15d
    *(bytes<0>*)<sym> = t465;

    // 0x141904f8d: lea r14d, [r10 + rsi]
    *(bytes<0>*)<sym> = t466;

    // 0x141904f91: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v2673;

    // 0x141904f9c: and r12d, edx
    *(bytes<0>*)<sym> = t467;

    // 0x141904f9f: cmp r11d, r15d
    *(bytes<0>*)<sym> = t468;

    // 0x141904fa2: adc r9d, r14d
    *(bytes<0>*)<sym> = t469;

    // 0x141904faf: and r15d, edx
    *(bytes<0>*)<sym> = t470;

    // 0x141904fb9: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t471;
    *(uint8_t*)0x7fff001fedbe = t472;
    *(uint8_t*)0x7fff001fedbd = t473;
    *(uint8_t*)0x7fff001fedbc = t474;
    *(uint8_t*)0x7fff001fedbb = t475;
    *(uint8_t*)0x7fff001fedba = t476;
    *(uint8_t*)0x7fff001fedb9 = t477;
    *(uint64_t*)0x7fff001fedb8 = v4098;

    // 0x141904fc1: cmp r15d, r12d
    *(bytes<0>*)<sym> = t478;

    // 0x141904fc4: adc r8d, r11d
    *(bytes<0>*)<sym> = t479;

    // 0x141904fca: cmp ebx, r12d
    *(bytes<0>*)<sym> = t480;

    // 0x141904fd4: test r14d, 0x3fffff
    *(bytes<0>*)<sym> = t467;

    // 0x141904fdf: and r12d, r10d
    *(bytes<0>*)<sym> = t481;

    // 0x141904fe2: or r12d, r15d
    *(bytes<0>*)<sym> = t482;

    // 0x141904fe5: add r12d, r8d
    *(bytes<0>*)<sym> = t483;

    // 0x14190504c: lea r14d, [rax + rcx]
    *(bytes<0>*)<sym> = t461;

    // 0x141905053: add r14d, edi
    *(bytes<0>*)<sym> = t484;

    // 0x14190505c: and r15d, edx
    *(bytes<0>*)<sym> = t485;

    // 0x14190505f: and r14d, edx
    *(bytes<0>*)<sym> = t486;

    // 0x141905068: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4437;

    // 0x141905077: cmp r12d, r15d
    *(bytes<0>*)<sym> = t487;

    // 0x14190507d: add esi, eax
    *(bytes<0>*)<sym> = t488;

    // 0x141905083: and r12d, edx
    *(bytes<0>*)<sym> = t489;

    // 0x141905086: cmp r14d, r15d
    *(bytes<0>*)<sym> = t490;

    // 0x141905089: adc r10d, esi
    *(bytes<0>*)<sym> = t491;

    // 0x14190508f: and r15d, edx
    *(bytes<0>*)<sym> = t492;

    // 0x1419050a0: cmp r15d, r12d
    *(bytes<0>*)<sym> = t493;

    // 0x1419050a3: adc edx, r11d
    *(bytes<0>*)<sym> = t494;

    // 0x1419050a9: cmp edi, r12d
    *(bytes<0>*)<sym> = t495;

    // 0x1419050b2: test esi, 0x3fffff
    *(bytes<0>*)<sym> = t489;

    // 0x1419050bc: and edi, eax
    *(bytes<0>*)<sym> = t496;

    // 0x1419050be: or edi, r11d
    *(bytes<0>*)<sym> = t497;

    // 0x1419050c1: add edi, edx
    *(bytes<0>*)<sym> = t498;

    // 0x1419050f6: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v4711;

    // 0x1419050fd: mov ecx, r8d
    *(bytes<0>*)<sym> = t499;

    // 0x141905103: lea edx, [r8 + rsi]
    *(bytes<0>*)<sym> = t499;

    // 0x141905109: lea eax, [rcx + rcx]
    *(bytes<0>*)<sym> = t500;

    // 0x141905122: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14190512b: cmp bl, dl
    *(bytes<0>*)<sym> = t501;

    // 0x141905141: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4846;

    // 0x1419051b6: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xa4;
    *(uint8_t*)0x7fff001fedd6 = 0x95;
    *(uint8_t*)0x7fff001fedd5 = 0x1;
    *(uint8_t*)0x7fff001fedd4 = 0x3e;
    *(uint64_t*)0x7fff001fedd0 = v4965;

    // 0x141905202: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xde;
    *(uint8_t*)0x7fff001fed0e = 0xc8;
    *(uint8_t*)0x7fff001fed0d = 0x9e;
    *(uint8_t*)0x7fff001fed0c = 0xb4;
    *(uint8_t*)0x7fff001fed0b = 0xb5;
    *(uint8_t*)0x7fff001fed0a = 0x54;
    *(uint8_t*)0x7fff001fed09 = 0x1b;
    *(uint64_t*)0x7fff001fed08 = v5052;

    // 0x141905217: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x4;
    *(uint8_t*)0x7fff001fed16 = 0x1a;
    *(uint8_t*)0x7fff001fed15 = 0x74;
    *(uint8_t*)0x7fff001fed14 = 0x54;
    *(uint8_t*)0x7fff001fed13 = 0x3e;
    *(uint8_t*)0x7fff001fed12 = 0x9d;
    *(uint8_t*)0x7fff001fed11 = 0xc5;
    *(uint64_t*)0x7fff001fed10 = v5074;

    // 0x14190523d: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5126;

    // 0x141905274: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t502;
    *(uint8_t*)0x7fff001fedf6 = t503;
    *(uint8_t*)0x7fff001fedf5 = t504;
    *(uint8_t*)0x7fff001fedf4 = t505;
    *(uint8_t*)0x7fff001fedf3 = t506;
    *(uint8_t*)0x7fff001fedf2 = t507;
    *(uint8_t*)0x7fff001fedf1 = t508;
    *(uint64_t*)0x7fff001fedf0 = v4991;

    // 0x14190528d: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5230;

    // 0x14190529c: mov r9d, eax
    *(bytes<0>*)<sym> = t509;

    // 0x14190529f: mov dword ptr [rbp - 0xbc], eax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = t510;
    *(uint32_t*)0x7fff001fed74 = t509;

    // 0x1419052d2: mov qword ptr [r13 + r8], rcx
    *(uint8_t*)0x7fff001fed37 = 0xe2;
    *(uint8_t*)0x7fff001fed36 = 0xe3;
    *(uint8_t*)0x7fff001fed35 = 0x13;
    *(uint8_t*)0x7fff001fed34 = 0x8;
    *(uint8_t*)0x7fff001fed33 = 0xf3;
    *(uint8_t*)0x7fff001fed32 = 0xf1;
    *(uint8_t*)0x7fff001fed31 = 0xe1;
    *(uint64_t*)0x7fff001fed30 = v5307;

    // 0x1419052ed: cmp rsi, rax
    *(bytes<0>*)<sym> = t511;

    // 0x1419052f3: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5357;

    // 0x141905302: mov dword ptr [rbp - 0xb8], eax
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = t512;
    *(uint32_t*)0x7fff001fed78 = t513;

    // 0x14190530b: and ecx, eax
    *(bytes<0>*)<sym> = t514;

    // 0x14190530d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t515;
    *(uint8_t*)0x7fff001fee26 = t516;
    *(uint8_t*)0x7fff001fee25 = t517;
    *(uint8_t*)0x7fff001fee24 = t518;
    *(uint8_t*)0x7fff001fee23 = t519;
    *(uint8_t*)0x7fff001fee22 = t520;
    *(uint8_t*)0x7fff001fee21 = t521;
    *(uint64_t*)0x7fff001fee20 = v5384;

    // 0x1419053f4: mov qword ptr [rax + r9], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xfc;
    *(uint64_t*)0x7fff001ff008 = v5638;

    // 0x1419054a0: cmp r8, rax
    *(bytes<0>*)<sym> = t522;

    // 0x1419054a7: mov byte ptr [rbp - 4], r8b
    *(uint8_t*)0x7fff001fee2c = t523;
    *(uint8_t*)0x7fff001fee2c = t523;

    // 0x1419054e6: cmp rdi, rax
    *(bytes<0>*)<sym> = t524;

    // 0x1419054ec: mov ebx, ecx
    *(bytes<0>*)<sym> = t525;

    // 0x1419054ee: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = t525;

    // 0x141905531: cmp rdi, rcx
    *(bytes<0>*)<sym> = t526;

    // 0x141905537: mov r15d, edx
    *(bytes<0>*)<sym> = t527;

    // 0x14190553a: mov dword ptr [rbp - 0xb4], edx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = t528;
    *(uint32_t*)0x7fff001fed7c = t527;

    // 0x14190559c: movzx eax, al
    *(bytes<0>*)<sym> = t529;
    *(bytes<0>*)<sym> = t530;

    // 0x14190559f: and eax, r15d
    *(bytes<0>*)<sym> = t531;

    // 0x1419055a2: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t532;
    *(uint8_t*)0x7fff001fedce = t533;
    *(uint8_t*)0x7fff001fedcd = t534;
    *(uint8_t*)0x7fff001fedcc = t535;
    *(uint8_t*)0x7fff001fedcb = t536;
    *(uint8_t*)0x7fff001fedca = t537;
    *(uint8_t*)0x7fff001fedc9 = t538;
    *(uint64_t*)0x7fff001fedc8 = v6148;

    // 0x1419055b7: cmp r14, rax
    *(bytes<0>*)<sym> = 0x858beb194e94db4f;

    // 0x1419055be: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1419055fb: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x3052a06389c4e30c;

    // 0x141905602: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141905645: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xa16d171e0f2a05a4;

    // 0x14190564b: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1419056b5: and ecx, eax
    *(bytes<0>*)<sym> = t539;

    // 0x1419056b7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t540;
    *(uint8_t*)0x7fff001fee26 = t541;
    *(uint8_t*)0x7fff001fee25 = t542;
    *(uint8_t*)0x7fff001fee24 = t543;
    *(uint8_t*)0x7fff001fee23 = t544;
    *(uint8_t*)0x7fff001fee22 = t545;
    *(uint8_t*)0x7fff001fee21 = t546;
    *(uint64_t*)0x7fff001fee20 = v6465;

    // 0x1419056c8: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6491;

    // 0x141905728: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x5a;
    *(uint8_t*)0x7fff001fedc6 = 0xff;
    *(uint8_t*)0x7fff001fedc5 = 0x4e;
    *(uint8_t*)0x7fff001fedc4 = 0x45;
    *(uint8_t*)0x7fff001fedc3 = 0xd1;
    *(uint8_t*)0x7fff001fedc2 = 0xf;
    *(uint8_t*)0x7fff001fedc1 = 0x48;
    *(uint64_t*)0x7fff001fedc0 = v6595;

    // 0x141905750: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6654;

    // 0x1419057eb: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t547;
    *(uint8_t*)0x7fff001fedee = t548;
    *(uint8_t*)0x7fff001feded = t549;
    *(uint8_t*)0x7fff001fedec = t550;
    *(uint8_t*)0x7fff001fedeb = t551;
    *(uint8_t*)0x7fff001fedea = t552;
    *(uint8_t*)0x7fff001fede9 = t553;
    *(uint64_t*)0x7fff001fede8 = v6854;

    // 0x14190581e: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6440;

    // 0x14190592e: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t554;
    *(uint8_t*)0x7fff001fedb6 = t555;
    *(uint8_t*)0x7fff001fedb5 = t556;
    *(uint8_t*)0x7fff001fedb4 = t557;
    *(uint8_t*)0x7fff001fedb3 = t558;
    *(uint8_t*)0x7fff001fedb2 = t559;
    *(uint8_t*)0x7fff001fedb1 = t560;
    *(uint64_t*)0x7fff001fedb0 = v7221;

    // 0x141905946: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t561;
    *(uint8_t*)0x7fff001fedde = t562;
    *(uint8_t*)0x7fff001feddd = t563;
    *(uint8_t*)0x7fff001feddc = t564;
    *(uint8_t*)0x7fff001feddb = t565;
    *(uint8_t*)0x7fff001fedda = t566;
    *(uint8_t*)0x7fff001fedd9 = t567;
    *(uint64_t*)0x7fff001fedd8 = v7253;

    // 0x1419059aa: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = t568;
    *(uint8_t*)0x7fff001fed8e = t569;
    *(uint8_t*)0x7fff001fed8d = t570;
    *(uint8_t*)0x7fff001fed8c = t571;
    *(uint8_t*)0x7fff001fed8b = t572;
    *(uint8_t*)0x7fff001fed8a = t573;
    *(uint8_t*)0x7fff001fed89 = t574;
    *(uint64_t*)0x7fff001fed88 = v7365;

    // 0x1419059b1: mov eax, dword ptr [rbp - 0xb4]
    *(bytes<0>*)<sym> = t527;

    // 0x1419059ba: movzx eax, al
    *(bytes<0>*)<sym> = t575;
    *(bytes<0>*)<sym> = t576;

    // 0x1419059bd: mov r8d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t525;

    // 0x1419059c1: and r8d, eax
    *(bytes<0>*)<sym> = t577;

    // 0x1419059e6: mov edx, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t513;

    // 0x141905a08: movzx edx, dl
    *(bytes<0>*)<sym> = t578;
    *(bytes<0>*)<sym> = t579;

    // 0x141905a0b: and edx, r9d
    *(bytes<0>*)<sym> = t580;

    // 0x141905a13: or eax, r8d
    *(bytes<0>*)<sym> = t581;

    // 0x141905a1b: or eax, edx
    *(bytes<0>*)<sym> = t582;

    // 0x141905a1d: or eax, ecx
    *(bytes<0>*)<sym> = t583;

    // 0x141905a86: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7626;

    // 0x141905ac7: xor r10d, esi
    *(bytes<0>*)<sym> = t584;

    // 0x141905aec: imul r8d, r10d
    *(bytes<0>*)<sym> = t585;

    // 0x141905af0: xor eax, r11d
    *(bytes<0>*)<sym> = t586;

    // 0x141905af3: imul esi, eax
    *(bytes<0>*)<sym> = t587;

    // 0x141905af6: xor esi, r8d
    *(bytes<0>*)<sym> = t588;

    // 0x141905b10: mov ecx, esi
    *(bytes<0>*)<sym> = t589;

    // 0x141905bad: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8021;

    // 0x141905c78: and eax, 0x6e97364
    *(bytes<0>*)<sym> = t590;

    // 0x141905c80: cmp r9, r10
    *(bytes<0>*)<sym> = t591;

    // 0x141905c87: or r14d, eax
    *(bytes<0>*)<sym> = t592;

    // 0x141905c8a: cmp r10, r11
    *(bytes<0>*)<sym> = t593;

    // 0x141905c98: mov qword ptr [r11], r13
    *(uint8_t*)0x7fff001fee47 = t594;
    *(uint8_t*)0x7fff001fee46 = t595;
    *(uint8_t*)0x7fff001fee45 = t596;
    *(uint8_t*)0x7fff001fee44 = t597;
    *(uint8_t*)0x7fff001fee43 = t598;
    *(uint8_t*)0x7fff001fee42 = t599;
    *(uint8_t*)0x7fff001fee41 = t600;
    *(uint64_t*)0x7fff001fee40 = v8301;

    // 0x141905c9b: mov qword ptr [r11 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t601;
    *(uint8_t*)0x7fff001fee4e = t602;
    *(uint8_t*)0x7fff001fee4d = t603;
    *(uint8_t*)0x7fff001fee4c = t604;
    *(uint8_t*)0x7fff001fee4b = t605;
    *(uint8_t*)0x7fff001fee4a = t606;
    *(uint8_t*)0x7fff001fee49 = t607;
    *(uint64_t*)0x7fff001fee48 = v7132;

    // 0x141905ca3: mov qword ptr [r11 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t608;
    *(uint8_t*)0x7fff001fee76 = t609;
    *(uint8_t*)0x7fff001fee75 = t610;
    *(uint8_t*)0x7fff001fee74 = t611;
    *(uint8_t*)0x7fff001fee73 = t612;
    *(uint8_t*)0x7fff001fee72 = t613;
    *(uint8_t*)0x7fff001fee71 = t614;
    *(uint64_t*)0x7fff001fee70 = v8325;

    // 0x141905cae: mov qword ptr [r11 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t615;
    *(uint8_t*)0x7fff001fee96 = t616;
    *(uint8_t*)0x7fff001fee95 = t617;
    *(uint8_t*)0x7fff001fee94 = t618;
    *(uint8_t*)0x7fff001fee93 = t619;
    *(uint8_t*)0x7fff001fee92 = t620;
    *(uint8_t*)0x7fff001fee91 = t621;
    *(uint64_t*)0x7fff001fee90 = v8338;

    // 0x141905cb2: mov qword ptr [r11 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v7650;

    // 0x141905cbd: mov qword ptr [r11 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v8362;

    // 0x141905ccb: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t622;
    *(uint8_t*)0x7fff001fef2e = t623;
    *(uint8_t*)0x7fff001fef2d = t624;
    *(uint8_t*)0x7fff001fef2c = t625;
    *(uint8_t*)0x7fff001fef2b = t626;
    *(uint8_t*)0x7fff001fef2a = t627;
    *(uint8_t*)0x7fff001fef29 = t628;
    *(uint64_t*)0x7fff001fef28 = v8375;

    // 0x141905cd9: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8388;

    // 0x141905ce0: mov qword ptr [r11 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v8094;

    // 0x141905ce7: mov qword ptr [r11 + 0x158], rbx
    *(uint8_t*)0x7fff001fef9f = t629;
    *(uint8_t*)0x7fff001fef9e = t630;
    *(uint8_t*)0x7fff001fef9d = t631;
    *(uint8_t*)0x7fff001fef9c = t632;
    *(uint8_t*)0x7fff001fef9b = t633;
    *(uint8_t*)0x7fff001fef9a = t634;
    *(uint8_t*)0x7fff001fef99 = t635;
    *(uint64_t*)0x7fff001fef98 = v8218;

    // 0x141905cee: adc r8d, 0
    *(bytes<0>*)<sym> = t636;

    // 0x141905cf2: sub r8d, r14d
    *(bytes<0>*)<sym> = t637;

    // 0x141905cf5: add r8d, 0x374b9b2
    *(bytes<0>*)<sym> = t638;

    // 0x141905d2f: mov qword ptr [r11 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t639;
    *(uint8_t*)0x7fff001fefb6 = t640;
    *(uint8_t*)0x7fff001fefb5 = t641;
    *(uint8_t*)0x7fff001fefb4 = t642;
    *(uint8_t*)0x7fff001fefb3 = t643;
    *(uint8_t*)0x7fff001fefb2 = t644;
    *(uint8_t*)0x7fff001fefb1 = t645;
    *(uint64_t*)0x7fff001fefb0 = v8526;

    // 0x141905da3: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x6a;
    *(uint8_t*)0x7fff001fefde = 0x41;
    *(uint8_t*)0x7fff001fefdd = 0x33;
    *(uint8_t*)0x7fff001fefdc = 0x97;
    *(uint8_t*)0x7fff001fefdb = 0x8c;
    *(uint8_t*)0x7fff001fefda = 0xb6;
    *(uint8_t*)0x7fff001fefd9 = 0x2c;
    *(uint64_t*)0x7fff001fefd8 = v8633;

    // 0x1403a6aca: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x6a;
    *(uint64_t*)0x7fff001fee38 = 0x1403a6acf;

    // 0x1403a6ad7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x6a;
    *(uint64_t*)0x7fff001feff8 = 0x1403a6adb;

    // 0x14000fc44: push rsi
    *(uint8_t*)0x7fff001feff7 = t646;
    *(uint8_t*)0x7fff001feff6 = t647;
    *(uint8_t*)0x7fff001feff5 = t648;
    *(uint8_t*)0x7fff001feff4 = t649;
    *(uint8_t*)0x7fff001feff3 = t650;
    *(uint8_t*)0x7fff001feff2 = t651;
    *(uint8_t*)0x7fff001feff1 = t652;
    *(uint64_t*)0x7fff001feff0 = v8920;

    // 0x14000fc45: push rbx
    *(uint8_t*)0x7fff001fefef = t653;
    *(uint8_t*)0x7fff001fefee = t654;
    *(uint8_t*)0x7fff001fefed = t655;
    *(uint8_t*)0x7fff001fefec = t656;
    *(uint8_t*)0x7fff001fefeb = t657;
    *(uint8_t*)0x7fff001fefea = t658;
    *(uint8_t*)0x7fff001fefe9 = t659;
    *(uint64_t*)0x7fff001fefe8 = v8950;

    // 0x14000fcbb: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0xfc;
    *(uint64_t*)0x7fff001fefb8 = 0x14000fcbd;

    // 0x3a0f22aff8a69037: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t660;
    *(uint8_t*)0x79d3524c63f4332e = t660;

    // 0x3a0f22aff8a69039: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t661;
    *(uint8_t*)0x79d3524c63f4332e = t661;

    // 0x3a0f22aff8a6903b: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t662;
    *(uint8_t*)0x79d3524c63f4332e = t662;

    // 0x3a0f22aff8a6903d: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t663;
    *(uint8_t*)0x79d3524c63f4332e = t663;

    // 0x3a0f22aff8a6903f: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t664;
    *(uint8_t*)0x79d3524c63f4332e = t664;

    // 0x3a0f22aff8a69041: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t665;
    *(uint8_t*)0x79d3524c63f4332e = t665;

    // 0x3a0f22aff8a69043: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t666;
    *(uint8_t*)0x79d3524c63f4332e = t666;

    // 0x3a0f22aff8a69045: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t667;
    *(uint8_t*)0x79d3524c63f4332e = t667;

    // 0x3a0f22aff8a69047: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t668;
    *(uint8_t*)0x79d3524c63f4332e = t668;

    // 0x3a0f22aff8a69049: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t669;
    *(uint8_t*)0x79d3524c63f4332e = t669;

    // 0x3a0f22aff8a6904b: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t670;
    *(uint8_t*)0x79d3524c63f4332e = t670;

    // 0x3a0f22aff8a6904d: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t671;
    *(uint8_t*)0x79d3524c63f4332e = t671;

    // 0x3a0f22aff8a6904f: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t672;
    *(uint8_t*)0x79d3524c63f4332e = t672;

    // 0x3a0f22aff8a69051: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t673;
    *(uint8_t*)0x79d3524c63f4332e = t673;

    // 0x3a0f22aff8a69053: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t674;
    *(uint8_t*)0x79d3524c63f4332e = t674;

    // 0x3a0f22aff8a69055: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t675;
    *(uint8_t*)0x79d3524c63f4332e = t675;

    // 0x3a0f22aff8a69057: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t676;
    *(uint8_t*)0x79d3524c63f4332e = t676;

    // 0x3a0f22aff8a69059: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t677;
    *(uint8_t*)0x79d3524c63f4332e = t677;

    // 0x3a0f22aff8a6905b: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t678;
    *(uint8_t*)0x79d3524c63f4332e = t678;

    // 0x3a0f22aff8a6905d: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t679;
    *(uint8_t*)0x79d3524c63f4332e = t679;

    // 0x3a0f22aff8a6905f: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t680;
    *(uint8_t*)0x79d3524c63f4332e = t680;

    // 0x3a0f22aff8a69061: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t681;
    *(uint8_t*)0x79d3524c63f4332e = t681;

    // 0x3a0f22aff8a69063: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t682;
    *(uint8_t*)0x79d3524c63f4332e = t682;

    // 0x3a0f22aff8a69065: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t683;
    *(uint8_t*)0x79d3524c63f4332e = t683;

    // 0x3a0f22aff8a69067: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t684;
    *(uint8_t*)0x79d3524c63f4332e = t684;

    // 0x3a0f22aff8a69069: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t685;
    *(uint8_t*)0x79d3524c63f4332e = t685;

    // 0x3a0f22aff8a6906b: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t686;
    *(uint8_t*)0x79d3524c63f4332e = t686;

    // 0x3a0f22aff8a6906d: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t687;
    *(uint8_t*)0x79d3524c63f4332e = t687;

    // 0x3a0f22aff8a6906f: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t688;
    *(uint8_t*)0x79d3524c63f4332e = t688;

    // 0x3a0f22aff8a69071: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t689;
    *(uint8_t*)0x79d3524c63f4332e = t689;

    // 0x3a0f22aff8a69073: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t690;
    *(uint8_t*)0x79d3524c63f4332e = t690;

    // 0x3a0f22aff8a69075: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t691;
    *(uint8_t*)0x79d3524c63f4332e = t691;

    // 0x3a0f22aff8a69077: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t692;
    *(uint8_t*)0x79d3524c63f4332e = t692;

    // 0x3a0f22aff8a69079: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t693;
    *(uint8_t*)0x79d3524c63f4332e = t693;

    // 0x3a0f22aff8a6907b: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t694;
    *(uint8_t*)0x79d3524c63f4332e = t694;

    // 0x3a0f22aff8a6907d: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t695;
    *(uint8_t*)0x79d3524c63f4332e = t695;

    // 0x3a0f22aff8a6907f: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t696;
    *(uint8_t*)0x79d3524c63f4332e = t696;

    // 0x3a0f22aff8a69081: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t697;
    *(uint8_t*)0x79d3524c63f4332e = t697;

    // 0x3a0f22aff8a69083: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t698;
    *(uint8_t*)0x79d3524c63f4332e = t698;

    // 0x3a0f22aff8a69085: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t699;
    *(uint8_t*)0x79d3524c63f4332e = t699;

    // 0x3a0f22aff8a69087: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t700;
    *(uint8_t*)0x79d3524c63f4332e = t700;

    // 0x3a0f22aff8a69089: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t701;
    *(uint8_t*)0x79d3524c63f4332e = t701;

    // 0x3a0f22aff8a6908b: add byte ptr [rax], al
    *(uint8_t*)0x79d3524c63f4332e = t702;
    *(uint8_t*)0x79d3524c63f4332e = t702;
```
