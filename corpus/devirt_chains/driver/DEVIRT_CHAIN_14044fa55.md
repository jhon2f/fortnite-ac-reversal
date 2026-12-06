# Devirtualized pseudocode — chain driver_14044fa55

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044fa55` |
| seed | `0x68187b3adc8e6ae0` |
| insns_emulated | `3808` |
| expected_insns | `1143` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe19d4d24663fe144` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1074 |
| raw mem_writes | 6564 |
| stmts after lifting | 2516 |
| constant-only writes before fold | 1511 |
| constant-only writes after fold  | 1511 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 801 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0xe19d4d24663fccee
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe19d4d24663fe146
```

## CSE common sub-expressions

```
    t1 = (v3736 >> 0x20)
    t2 = (v4808 ^ v4806)
    t3 = (v4810 * v4806)
    t4 = (v4821 >> 0x3c)
    t5 = (v4830 >> 0x20)
    t6 = (v4832 >> (zext<64>(extract<7:0>(v4823)) & 0x3f))
    t7 = (v4839 ^ v4817)
    t8 = (v4855 ^ v4853)
    t9 = (v4857 * v4853)
   t10 = (v4868 >> 0x3c)
   t11 = (v4877 >> 0x20)
   t12 = (v4879 >> (zext<64>(extract<7:0>(v4870)) & 0x3f))
   t13 = (v4846 * v4806)
   t14 = (v4886 ^ v4864)
   t15 = (v4897 * v4853)
   t16 = (v4910 ^ v4908)
   t17 = (v4912 * v4908)
   t18 = (v4923 >> 0x3c)
   t19 = (v4943 >> 0x20)
   t20 = (v4945 >> (zext<64>(extract<7:0>(v4925)) & 0x3f))
   t21 = (v4952 ^ v4919)
   t22 = (v4959 * v4908)
   t23 = (v4966 ^ v4893)
   t24 = (v4977 ^ v4970)
   t25 = (v4988 ^ v4986)
   t26 = (v4990 * v4986)
   t27 = (v5001 >> 0x3c)
   t28 = (v5010 >> 0x20)
   t29 = (v5012 >> (zext<64>(extract<7:0>(v5003)) & 0x3f))
   t30 = (v5019 ^ v4997)
   t31 = (v5026 * v4986)
   t32 = (v5033 ^ v4893)
   t33 = (v5044 ^ v5037)
   t34 = (v4904 ^ v4893)
   t35 = (v5071 + v5053)
   t36 = (v5046 | v4979)
   t37 = concat(0x0, ((v5093 == 1) ? 0x1 : 0x0))
   t38 = (v5099 ^ v5097)
   t39 = (v5101 * v5097)
   t40 = (v5112 >> 0x3c)
   t41 = (v5121 >> 0x20)
   t42 = (v5123 >> (zext<64>(extract<7:0>(v5114)) & 0x3f))
   t43 = (v5130 ^ v5108)
   t44 = (v5154 * v5097)
   t45 = (v5161 ^ v4893)
   t46 = concat(0x0, ((v5187 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v5233)
   t48 = (v5073 * v5241)
   t49 = (v5559 - v5516)
   t50 = (v5710 - v5702)
   t51 = (v5720 + v5712)
   t52 = (v5824 - v5734)
   t53 = (v5800 - v5734)
   t54 = (v5869 ^ v5867)
   t55 = (v5871 * v5867)
   t56 = (v5882 >> 0x3c)
   t57 = (v5891 >> 0x20)
   t58 = (v5893 >> (zext<64>(extract<7:0>(v5884)) & 0x3f))
   t59 = (v5907 + v5859)
   t60 = (v5900 ^ v5878)
   t61 = (v5917 * v5867)
   t62 = (v5930 ^ v5928)
   t63 = (v5932 * v5928)
   t64 = (v5943 >> 0x3c)
   t65 = (v5952 >> 0x20)
   t66 = (v5954 >> (zext<64>(extract<7:0>(v5945)) & 0x3f))
   t67 = (v5961 ^ v5939)
   t68 = (v5968 * v5928)
   t69 = (v6022 - v6014)
   t70 = (v5924 ^ v5975)
   t71 = (v6072 ^ v6070)
   t72 = (v6076 * v6070)
   t73 = (v6087 >> 0x3c)
   t74 = (v6096 >> 0x20)
   t75 = (v6098 >> (zext<64>(extract<7:0>(v6089)) & 0x3f))
   t76 = (v6105 ^ v6083)
   t77 = (v6129 * v6070)
   t78 = (v6136 ^ v5975)
   t79 = (v6163 ^ v6161)
   t80 = (v6176 * v6161)
   t81 = (v6187 >> 0x3c)
   t82 = (v6196 >> 0x20)
   t83 = (v6198 >> (zext<64>(extract<7:0>(v6189)) & 0x3f))
   t84 = (v6205 ^ v6183)
   t85 = (v6225 * v6161)
   t86 = (v6232 ^ v5975)
   t87 = concat(0x64b66032d34b3, ((v6251 == 1) ? 0x1 : 0x0))
   t88 = (v6074 ^ v6276)
   t89 = (v6278 * v6276)
   t90 = (v6289 >> 0x3c)
   t91 = (v6298 >> 0x20)
   t92 = (v6300 >> (zext<64>(extract<7:0>(v6291)) & 0x3f))
   t93 = (v6307 ^ v6285)
   t94 = (v6331 * v6276)
   t95 = (v6338 ^ v5975)
   t96 = (v6342 - v5734)
   t97 = (v6381 + v6373)
   t98 = (v6014 + v4397)
   t99 = concat(0x3faa63f3e1b20b, ((v6155 == 1) ? 0x1 : 0x0))
  t100 = concat(0x3faa63f3e1b20b, (((v6155 == 1) ? 0x1 : 0x0) & ((v6064 == 1) ? 0x1 : 0x0)))
  t101 = concat(0x3faa63f3e1b20b, ((((v6155 == 1) ? 0x1 : 0x0) & ((v6064 == 1) ? 0x1 : 0x0)) & ((v6251 == 1) ? 0x1 : 0x0)))
  t102 = zext<?>(v6424)
  t103 = (v6399 + v6440)
  t104 = (v6517 - v6519)
  t105 = (v6529 * v6521)
  t106 = (v6531 + v6519)
  t107 = (v6537 - v6544)
  t108 = (v6521 - v6531)
  t109 = (v6656 - v4453)
  t110 = (v6677 - v6531)
  t111 = (v6826 & v3736)
  t112 = (v6865 - v6851)
  t113 = (v6858 - v6851)
  t114 = (v6851 + v6904)
  t115 = (v6921 - v6904)
  t116 = (v6867 - v6904)
  t117 = (v6991 - v6993)
  t118 = (v7007 - v6993)
  t119 = (v7003 + v6993)
  t120 = (v7031 + v6993)
  t121 = (v7063 * v5234)
  t122 = (v7080 - v7067)
  t123 = (v7067 + v7053)
  t124 = (v7102 - v7100)
  t125 = (v7065 - v7128)
  t126 = concat(0x41cb244cb8f7b, ((v6251 == 1) ? 0x1 : 0x0))
  t127 = concat(0x41cb244cb8f7b, (((v6251 == 1) ? 0x1 : 0x0) & ((v6155 == 1) ? 0x1 : 0x0)))
  t128 = concat(0x41cb244cb8f7b, ((((v6251 == 1) ? 0x1 : 0x0) & ((v6155 == 1) ? 0x1 : 0x0)) & ((v6064 == 1) ? 0x1 : 0x0)))
  t129 = zext<?>(v7654)
  t130 = (v7816 - v7818)
  t131 = (v7818 + v7830)
  t132 = (v7834 - v7830)
  t133 = (v7820 - v7830)
  t134 = (v8252 - v8250)
  t135 = (v8262 + v8254)
  t136 = (v8286 - v8278)
  t137 = (v8296 + v8288)
  t138 = (v8320 - v8312)
  t139 = (v8312 + v4397)
  t140 = (v8338 + v8330)
  t141 = (v8373 * v8375)
  t142 = (v8381 * v8375)
  t143 = (v8387 + v8383)
  t144 = (v8409 + v8401)
  t145 = (v8431 + v8423)
  t146 = (v8453 + v8445)
  t147 = (v8475 + v8467)
  t148 = (v8477 + 0x618ea)
  t149 = (v8505 + v8497)
  t150 = (v8377 + v3536)
  t151 = (v8575 + v8567)
  t152 = (v8577 + v6450)
  t153 = extract<63:56>(v2048)
  t154 = extract<55:48>(v2048)
  t155 = extract<47:40>(v2048)
  t156 = extract<39:32>(v2048)
  t157 = extract<31:24>(v2048)
  t158 = extract<23:16>(v2048)
  t159 = extract<15:8>(v2048)
  t160 = extract<63:56>(v2050)
  t161 = extract<55:48>(v2050)
  t162 = extract<47:40>(v2050)
  t163 = extract<39:32>(v2050)
  t164 = extract<31:24>(v2050)
  t165 = extract<23:16>(v2050)
  t166 = extract<15:8>(v2050)
  t167 = extract<63:56>(v2054)
  t168 = extract<55:48>(v2054)
  t169 = extract<47:40>(v2054)
  t170 = extract<39:32>(v2054)
  t171 = extract<31:24>(v2054)
  t172 = extract<23:16>(v2054)
  t173 = extract<15:8>(v2054)
  t174 = extract<63:56>(v2058)
  t175 = extract<55:48>(v2058)
  t176 = extract<47:40>(v2058)
  t177 = extract<39:32>(v2058)
  t178 = extract<31:24>(v2058)
  t179 = extract<23:16>(v2058)
  t180 = extract<15:8>(v2058)
  t181 = extract<63:56>(v2056)
  t182 = extract<55:48>(v2056)
  t183 = extract<47:40>(v2056)
  t184 = extract<39:32>(v2056)
  t185 = extract<31:24>(v2056)
  t186 = extract<23:16>(v2056)
  t187 = extract<15:8>(v2056)
  t188 = extract<63:56>(v2051)
  t189 = extract<55:48>(v2051)
  t190 = extract<47:40>(v2051)
  t191 = extract<39:32>(v2051)
  t192 = extract<31:24>(v2051)
  t193 = extract<23:16>(v2051)
  t194 = extract<15:8>(v2051)
  t195 = extract<63:56>(v2053)
  t196 = extract<55:48>(v2053)
  t197 = extract<47:40>(v2053)
  t198 = extract<39:32>(v2053)
  t199 = extract<31:24>(v2053)
  t200 = extract<23:16>(v2053)
  t201 = extract<15:8>(v2053)
  t202 = extract<63:56>(v2055)
  t203 = extract<55:48>(v2055)
  t204 = extract<47:40>(v2055)
  t205 = extract<39:32>(v2055)
  t206 = extract<31:24>(v2055)
  t207 = extract<23:16>(v2055)
  t208 = extract<15:8>(v2055)
  t209 = extract<63:56>(v2057)
  t210 = extract<55:48>(v2057)
  t211 = extract<47:40>(v2057)
  t212 = extract<39:32>(v2057)
  t213 = extract<31:24>(v2057)
  t214 = extract<23:16>(v2057)
  t215 = extract<15:8>(v2057)
  t216 = extract<63:56>(v2403)
  t217 = extract<55:48>(v2403)
  t218 = extract<47:40>(v2403)
  t219 = extract<39:32>(v2403)
  t220 = extract<31:24>(v2403)
  t221 = extract<23:16>(v2403)
  t222 = extract<15:8>(v2403)
  t223 = extract<63:56>(v2059)
  t224 = extract<55:48>(v2059)
  t225 = extract<47:40>(v2059)
  t226 = extract<39:32>(v2059)
  t227 = extract<31:24>(v2059)
  t228 = extract<23:16>(v2059)
  t229 = extract<15:8>(v2059)
  t230 = extract<63:56>(v2049)
  t231 = extract<55:48>(v2049)
  t232 = extract<47:40>(v2049)
  t233 = extract<39:32>(v2049)
  t234 = extract<31:24>(v2049)
  t235 = extract<23:16>(v2049)
  t236 = extract<15:8>(v2049)
  t237 = extract<63:56>(v3736)
  t238 = extract<55:48>(v3736)
  t239 = extract<47:40>(v3736)
  t240 = extract<39:32>(v3736)
  t241 = extract<31:24>(v3736)
  t242 = extract<23:16>(v3736)
  t243 = extract<15:8>(v3736)
  t244 = extract<63:56>(v3749)
  t245 = extract<55:48>(v3749)
  t246 = extract<47:40>(v3749)
  t247 = extract<39:32>(v3749)
  t248 = extract<31:24>(v3749)
  t249 = extract<23:16>(v3749)
  t250 = extract<15:8>(v3749)
  t251 = extract<63:56>(v4410)
  t252 = extract<55:48>(v4410)
  t253 = extract<47:40>(v4410)
  t254 = extract<39:32>(v4410)
  t255 = extract<31:24>(v4410)
  t256 = extract<23:16>(v4410)
  t257 = extract<15:8>(v4410)
  t258 = extract<63:56>(v4423)
  t259 = extract<55:48>(v4423)
  t260 = extract<47:40>(v4423)
  t261 = extract<39:32>(v4423)
  t262 = extract<31:24>(v4423)
  t263 = extract<23:16>(v4423)
  t264 = extract<15:8>(v4423)
  t265 = extract<63:56>(v4440)
  t266 = extract<55:48>(v4440)
  t267 = extract<47:40>(v4440)
  t268 = extract<39:32>(v4440)
  t269 = extract<31:24>(v4440)
  t270 = extract<23:16>(v4440)
  t271 = extract<15:8>(v4440)
  t272 = extract<63:56>(v4453)
  t273 = extract<55:48>(v4453)
  t274 = extract<47:40>(v4453)
  t275 = extract<39:32>(v4453)
  t276 = extract<31:24>(v4453)
  t277 = extract<23:16>(v4453)
  t278 = extract<15:8>(v4453)
  t279 = extract<63:56>(v4494)
  t280 = extract<55:48>(v4494)
  t281 = extract<47:40>(v4494)
  t282 = extract<39:32>(v4494)
  t283 = extract<31:24>(v4494)
  t284 = extract<23:16>(v4494)
  t285 = extract<15:8>(v4494)
  t286 = extract<63:56>(v4466)
  t287 = extract<55:48>(v4466)
  t288 = extract<47:40>(v4466)
  t289 = extract<39:32>(v4466)
  t290 = extract<31:24>(v4466)
  t291 = extract<23:16>(v4466)
  t292 = extract<15:8>(v4466)
  t293 = extract<63:56>(v5053)
  t294 = extract<55:48>(v5053)
  t295 = extract<47:40>(v5053)
  t296 = extract<39:32>(v5053)
  t297 = extract<31:24>(v5053)
  t298 = extract<23:16>(v5053)
  t299 = extract<15:8>(v5053)
  t300 = extract<63:56>(v5139)
  t301 = extract<55:48>(v5139)
  t302 = extract<47:40>(v5139)
  t303 = extract<39:32>(v5139)
  t304 = extract<31:24>(v5139)
  t305 = extract<23:16>(v5139)
  t306 = extract<15:8>(v5139)
  t307 = (v5165 - v5172)
  t308 = (extract<31:0>(v5191) & extract<31:0>(v5095))
  t309 = extract<63:56>(v5234)
  t310 = extract<55:48>(v5234)
  t311 = extract<47:40>(v5234)
  t312 = extract<39:32>(v5234)
  t313 = extract<31:24>(v5233)
  t314 = extract<23:16>(v5233)
  t315 = extract<15:8>(v5233)
  t316 = (v6049 - v6056)
  t317 = (v6140 - v6147)
  t318 = extract<63:56>(v6074)
  t319 = extract<55:48>(v6074)
  t320 = extract<47:40>(v6074)
  t321 = extract<39:32>(v6074)
  t322 = extract<31:24>(v6074)
  t323 = extract<23:16>(v6074)
  t324 = extract<15:8>(v6074)
  t325 = (v6236 - v6243)
  t326 = ((v6251 == 1) ? 0x1 : 0x0)
  t327 = ((((v6155 == 1) ? 0x1 : 0x0) & ((v6064 == 1) ? 0x1 : 0x0)) & ((v6251 == 1) ? 0x1 : 0x0))
  t328 = zext<?>(v6423)
  t329 = extract<63:56>(v6450)
  t330 = extract<55:48>(v6450)
  t331 = extract<47:40>(v6450)
  t332 = extract<39:32>(v6450)
  t333 = extract<31:24>(v6450)
  t334 = extract<23:16>(v6450)
  t335 = extract<15:8>(v6450)
  t336 = extract<63:56>(v6794)
  t337 = extract<55:48>(v6794)
  t338 = extract<47:40>(v6794)
  t339 = extract<39:32>(v6794)
  t340 = extract<31:24>(v6794)
  t341 = extract<23:16>(v6794)
  t342 = extract<15:8>(v6794)
  t343 = extract<63:56>(v7286)
  t344 = extract<55:48>(v7286)
  t345 = extract<47:40>(v7286)
  t346 = extract<39:32>(v7286)
  t347 = extract<31:24>(v7286)
  t348 = extract<23:16>(v7286)
  t349 = extract<15:8>(v7286)
  t350 = extract<63:56>(v7299)
  t351 = extract<55:48>(v7299)
  t352 = extract<47:40>(v7299)
  t353 = extract<39:32>(v7299)
  t354 = extract<31:24>(v7299)
  t355 = extract<23:16>(v7299)
  t356 = extract<15:8>(v7299)
  t357 = extract<63:56>(v6989)
  t358 = extract<55:48>(v6989)
  t359 = extract<47:40>(v6989)
  t360 = extract<39:32>(v6989)
  t361 = extract<31:24>(v6989)
  t362 = extract<23:16>(v6989)
  t363 = extract<15:8>(v6989)
  t364 = extract<63:56>(v7035)
  t365 = extract<55:48>(v7035)
  t366 = extract<47:40>(v7035)
  t367 = extract<39:32>(v7035)
  t368 = extract<31:24>(v7035)
  t369 = extract<23:16>(v7035)
  t370 = extract<15:8>(v7035)
  t371 = extract<63:56>(v7043)
  t372 = extract<55:48>(v7043)
  t373 = extract<47:40>(v7043)
  t374 = extract<39:32>(v7043)
  t375 = extract<31:24>(v7043)
  t376 = extract<23:16>(v7043)
  t377 = extract<15:8>(v7043)
  t378 = extract<63:56>(v7168)
  t379 = extract<55:48>(v7168)
  t380 = extract<47:40>(v7168)
  t381 = extract<39:32>(v7168)
  t382 = extract<31:24>(v7168)
  t383 = extract<23:16>(v7168)
  t384 = extract<15:8>(v7168)
  t385 = ((((v6251 == 1) ? 0x1 : 0x0) & ((v6155 == 1) ? 0x1 : 0x0)) & ((v6064 == 1) ? 0x1 : 0x0))
  t386 = zext<?>(v7653)
  t387 = extract<63:56>(v7890)
  t388 = extract<55:48>(v7890)
  t389 = extract<47:40>(v7890)
  t390 = extract<39:32>(v7890)
  t391 = extract<31:24>(v7890)
  t392 = extract<23:16>(v7890)
  t393 = extract<15:8>(v7890)
  t394 = extract<63:56>(v8354)
  t395 = extract<55:48>(v8354)
  t396 = extract<47:40>(v8354)
  t397 = extract<39:32>(v8354)
  t398 = extract<31:24>(v8354)
  t399 = extract<23:16>(v8354)
  t400 = extract<15:8>(v8354)
  t401 = extract<7:0>(v8651)
  t402 = (0x2 * extract<7:0>(v8651))
  t403 = (0x3 * extract<7:0>(v8651))
  t404 = (0x4 * extract<7:0>(v8651))
  t405 = (0x5 * extract<7:0>(v8651))
  t406 = (0x6 * extract<7:0>(v8651))
  t407 = (0x7 * extract<7:0>(v8651))
  t408 = (0x8 * extract<7:0>(v8651))
  t409 = (0x9 * extract<7:0>(v8651))
  t410 = (0xa * extract<7:0>(v8651))
  t411 = (0xb * extract<7:0>(v8651))
  t412 = (0xc * extract<7:0>(v8651))
  t413 = (0xd * extract<7:0>(v8651))
  t414 = (0xe * extract<7:0>(v8651))
  t415 = (0xf * extract<7:0>(v8651))
  t416 = (0x10 * extract<7:0>(v8651))
  t417 = (0x11 * extract<7:0>(v8651))
  t418 = (0x12 * extract<7:0>(v8651))
  t419 = (0x13 * extract<7:0>(v8651))
  t420 = (0x14 * extract<7:0>(v8651))
  t421 = (0x15 * extract<7:0>(v8651))
  t422 = (0x16 * extract<7:0>(v8651))
  t423 = (0x17 * extract<7:0>(v8651))
  t424 = (0x18 * extract<7:0>(v8651))
  t425 = (0x19 * extract<7:0>(v8651))
  t426 = (0x1a * extract<7:0>(v8651))
  t427 = (0x1b * extract<7:0>(v8651))
  t428 = (0x1c * extract<7:0>(v8651))
  t429 = (0x1d * extract<7:0>(v8651))
  t430 = (0x1e * extract<7:0>(v8651))
  t431 = (0x1f * extract<7:0>(v8651))
  t432 = (0x20 * extract<7:0>(v8651))
  t433 = (0x21 * extract<7:0>(v8651))
  t434 = (0x22 * extract<7:0>(v8651))
  t435 = (0x23 * extract<7:0>(v8651))
  t436 = (0x24 * extract<7:0>(v8651))
  t437 = (0x25 * extract<7:0>(v8651))
  t438 = (0x26 * extract<7:0>(v8651))
  t439 = (0x27 * extract<7:0>(v8651))
  t440 = (0x28 * extract<7:0>(v8651))
  t441 = (0x29 * extract<7:0>(v8651))
  t442 = (0x2a * extract<7:0>(v8651))
  t443 = (0x2b * extract<7:0>(v8651))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14018a4ab: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141489054: mov rbp, rsp
    rbp = v2770;

    // 0x14148905e: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x141489066: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141489075: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141489094: mov r9, rdx
    r9 = v2820;

    // 0x1414890b1: mov rsi, rcx
    rsi = v2840;

    // 0x1414890b4: mov r10, rcx
    r10 = v2840;

    // 0x1414890b7: xor rsi, rdx
    rsi = v2842;

    // 0x1414890be: mov rcx, rsi
    rcx = v2855;

    // 0x1414890c5: mov r8, rsi
    r8 = v2855;

    // 0x1414890d2: mov r11, r8
    r11 = v2884;

    // 0x1414890df: mov r8, r10
    r8 = v2846;

    // 0x1414890e2: mov r15, r10
    r15 = v2846;

    // 0x1414890e5: xor r8, rsi
    r8 = v2893;

    // 0x1414890ec: mov rcx, r8
    rcx = v2906;

    // 0x1414890f3: mov r10, r8
    r10 = v2906;

    // 0x141489130: mov rsi, r15
    rsi = v2897;

    // 0x141489133: mov r13, r15
    r13 = v2897;

    // 0x14148913a: xor rsi, rdx
    rsi = v2985;

    // 0x141489141: mov rcx, rsi
    rcx = v3009;

    // 0x141489148: mov r8, rsi
    r8 = v3009;

    // 0x141489159: mov r15, r11
    r15 = v2935;

    // 0x141489175: mov r11, rdx
    r11 = v3086;

    // 0x141489189: mov rsi, r13
    rsi = v2989;

    // 0x14148918c: xor rsi, rdx
    rsi = v3101;

    // 0x141489193: mov rcx, rsi
    rcx = v3112;

    // 0x14148919a: mov r8, rsi
    r8 = v3112;

    // 0x1414891d3: imul rcx, r11
    rcx = v3194;

    // 0x1414891ea: mov r13, rsi
    r13 = v3217;

    // 0x141489217: mov r8, rsi
    r8 = v3268;

    // 0x141489228: mov r15, rsi
    r15 = v3283;

    // 0x141489237: mov r10, r14
    r10 = v2792;

    // 0x14148923d: mov rcx, r8
    rcx = v3270;

    // 0x141489240: or rcx, r13
    rcx = v3329;

    // 0x141489243: imul rdi, rcx
    rdi = v3303;

    // 0x141489268: mov r14, r9
    r14 = v2828;

    // 0x14148926f: mov rdx, r11
    rdx = v3187;

    // 0x141489272: imul r8, r11
    r8 = v3382;

    // 0x141489282: imul rdi, rcx
    rdi = v3398;

    // 0x1414892ab: imul r8, r11
    r8 = v3464;

    // 0x1414892b8: mov r11, r10
    r11 = v3319;

    // 0x1414892be: imul rdi, rcx
    rdi = v3478;

    // 0x1414892d6: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14148931a: imul r8, rdx
    r8 = v3597;

    // 0x14148932a: imul rdi, rcx
    rdi = v3611;

    // 0x141489353: imul r8, rdx
    r8 = v3677;

    // 0x14148935d: imul rdi, rcx
    rdi = v3691;

    // 0x14148936f: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x14148937e: shr r8, cl
    r8 = t1;

    // 0x1414893a8: mov r9, rbx
    r9 = v2807;

    // 0x1414893f9: mov rdi, r11
    rdi = v3494;

    // 0x141489430: mov r8, r14
    r8 = v3380;

    // 0x14148944a: mov r8, rax
    r8 = v3919;

    // 0x141489451: sub rsi, rcx
    rsi = v3998;

    // 0x141489468: imul r10, rdx
    r10 = v3990;

    // 0x14148946f: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3238;

    // 0x141489477: add rax, rcx
    rax = v4006;

    // 0x1414894cd: add rsi, rcx
    rsi = v4091;

    // 0x1414894e0: imul r10, rdx
    r10 = v4155;

    // 0x1414894ee: sub r15, rax
    r15 = v4209;

    // 0x141489501: add rsi, rax
    rsi = v4235;

    // 0x14148950f: add rsi, rcx
    rsi = v4243;

    // 0x141489519: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2794;

    // 0x141489520: mov rcx, r10
    rcx = v4285;

    // 0x141489531: mov rax, rcx
    rax = v4289;

    // 0x141489537: mov rdi, rax
    rdi = v4300;

    // 0x14148953f: mov r8, qword ptr [rbp - 0x10]
    r8 = v4070;

    // 0x141489543: lea rax, [r8 + rbp]
    rax = v2782;

    // 0x141489579: add rax, rdi
    rax = v4305;

    // 0x14148957e: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141489589: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141489595: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1414895a6: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x1414895ae: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1414895bd: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1414895c9: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1414895ef: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x141489626: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3342;

    // 0x141489642: lea rcx, [rax + r9]
    rcx = v4565;

    // 0x141489646: mov rbx, rcx
    rbx = v4567;

    // 0x141489649: sub rcx, rdi
    rcx = v4567;

    // 0x14148964c: mov rdi, rax
    rdi = v4381;

    // 0x141489693: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3823;

    // 0x1414896a7: mov rax, qword ptr [rbp - 0xe0]
    rax = v3536;

    // 0x1414896d0: sub r9, rcx
    r9 = v4745;

    // 0x1414896e5: add rsi, rdx
    rsi = v4679;

    // 0x1414896e8: add rsi, rcx
    rsi = v4779;

    // 0x1414896fc: mov rbx, r8
    rbx = v4438;

    // 0x1414896ff: xor rbx, r9
    rbx = t2;

    // 0x141489702: imul rbx, r9
    rbx = t3;

    // 0x141489706: mov rcx, rbx
    rcx = v4817;

    // 0x141489709: shr rcx, 0x3c
    rcx = t4;

    // 0x14148970d: mov rax, rbx
    rax = v4817;

    // 0x141489710: shr rax, 0x20
    rax = t5;

    // 0x141489714: shr rax, cl
    rax = t6;

    // 0x141489717: xor rax, rbx
    rax = t7;

    // 0x141489724: mov r15, r8
    r15 = v4438;

    // 0x141489727: xor r15, rbx
    r15 = t8;

    // 0x14148972a: imul r15, rbx
    r15 = t9;

    // 0x14148972e: mov rcx, r15
    rcx = v4864;

    // 0x141489731: shr rcx, 0x3c
    rcx = t10;

    // 0x141489735: mov r13, r15
    r13 = v4864;

    // 0x141489738: shr r13, 0x20
    r13 = t11;

    // 0x14148973c: shr r13, cl
    r13 = t12;

    // 0x14148973f: imul rax, r9
    rax = t13;

    // 0x141489743: xor r13, r15
    r13 = t14;

    // 0x141489746: imul r13, rbx
    r13 = t15;

    // 0x141489754: mov rbx, r8
    rbx = v4438;

    // 0x141489757: xor rbx, r9
    rbx = t16;

    // 0x14148975a: imul rbx, r9
    rbx = t17;

    // 0x14148975e: mov rcx, rbx
    rcx = v4919;

    // 0x141489761: shr rcx, 0x3c
    rcx = t18;

    // 0x14148976c: mov r12, rbx
    r12 = v4919;

    // 0x14148976f: shr r12, 0x20
    r12 = t19;

    // 0x141489773: shr r12, cl
    r12 = t20;

    // 0x141489776: xor r12, rbx
    r12 = t21;

    // 0x141489779: imul r12, r9
    r12 = t22;

    // 0x14148977d: xor r12, rax
    r12 = t23;

    // 0x14148978a: xor r15, r12
    r15 = t24;

    // 0x141489797: mov rbx, r8
    rbx = v4438;

    // 0x14148979a: xor rbx, r9
    rbx = t25;

    // 0x14148979d: imul rbx, r9
    rbx = t26;

    // 0x1414897a1: mov rcx, rbx
    rcx = v4997;

    // 0x1414897a4: shr rcx, 0x3c
    rcx = t27;

    // 0x1414897a8: mov r12, rbx
    r12 = v4997;

    // 0x1414897ab: shr r12, 0x20
    r12 = t28;

    // 0x1414897af: shr r12, cl
    r12 = t29;

    // 0x1414897b2: xor r12, rbx
    r12 = t30;

    // 0x1414897b5: imul r12, r9
    r12 = t31;

    // 0x1414897b9: xor r12, rax
    r12 = t32;

    // 0x1414897c6: xor rcx, r12
    rcx = t33;

    // 0x1414897c9: xor r13, rax
    r13 = t34;

    // 0x1414897dd: add r9, r13
    r9 = t35;

    // 0x1414897e2: or rcx, r15
    rcx = t36;

    // 0x1414897e5: sete bl
    rbx = t37;

    // 0x1414897f2: mov r12, r8
    r12 = v4438;

    // 0x1414897f5: xor r12, r15
    r12 = t38;

    // 0x1414897f8: imul r12, r15
    r12 = t39;

    // 0x1414897fc: mov rcx, r12
    rcx = v5108;

    // 0x1414897ff: shr rcx, 0x3c
    rcx = t40;

    // 0x141489803: mov r13, r12
    r13 = v5108;

    // 0x141489806: shr r13, 0x20
    r13 = t41;

    // 0x14148980a: shr r13, cl
    r13 = t42;

    // 0x141489817: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3749;

    // 0x14148981b: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3426;

    // 0x141489823: xor r13, r12
    r13 = t43;

    // 0x141489826: imul r13, r15
    r13 = t44;

    // 0x14148982a: xor r13, rax
    r13 = t45;

    // 0x14148983c: sete cl
    rcx = t46;

    // 0x14148983f: mov r12, rcx
    r12 = v5189;

    // 0x14148984c: mov r15, r10
    r15 = v4436;

    // 0x141489856: mov rcx, r15
    rcx = v5204;

    // 0x14148985d: mov rax, r15
    rax = v5204;

    // 0x141489867: and r12d, ebx
    r12 = t47;

    // 0x14148986a: mov rdi, r12
    rdi = v5234;

    // 0x141489882: mov r14, r10
    r14 = v4436;

    // 0x14148988c: mov rcx, r14
    rcx = v5276;

    // 0x141489893: mov r15, r14
    r15 = v5276;

    // 0x1414898b4: mov rdx, rcx
    rdx = v5325;

    // 0x1414898c8: mov r15, r10
    r15 = v4436;

    // 0x1414898d2: mov rcx, r15
    rcx = v5356;

    // 0x1414898d9: mov rbx, r15
    rbx = v5356;

    // 0x1414898f7: mov r15, r10
    r15 = v4436;

    // 0x141489908: mov rcx, r15
    rcx = v5425;

    // 0x14148990f: mov r12, r15
    r12 = v5425;

    // 0x141489926: mov r13, rcx
    r13 = v5456;

    // 0x141489947: mov r14, rcx
    r14 = v5496;

    // 0x141489951: imul r9, rdi
    r9 = t48;

    // 0x141489955: mov r11, qword ptr [rbp - 0x30]
    r11 = v3823;

    // 0x141489965: mov rsi, r11
    rsi = v5520;

    // 0x141489968: mov r12, qword ptr [rbp - 0x20]
    r12 = v3919;

    // 0x14148997d: sub rbx, r9
    rbx = t49;

    // 0x141489984: mov rcx, r13
    rcx = v5463;

    // 0x14148999d: mov r15, r10
    r15 = v4436;

    // 0x1414899a7: mov rcx, r15
    rcx = v5609;

    // 0x1414899ae: mov r10, r15
    r10 = v5609;

    // 0x1414899c2: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3508;

    // 0x1414899c6: mov r11, qword ptr [rbp - 0x50]
    r11 = v3784;

    // 0x1414899e6: add rbx, r9
    rbx = v5516;

    // 0x1414899e9: mov rax, r10
    rax = v5684;

    // 0x1414899ec: sub rax, rbx
    rax = t50;

    // 0x1414899f9: add r14, rax
    r14 = t51;

    // 0x141489a00: add r14, rbx
    r14 = v5702;

    // 0x141489a0d: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2897;

    // 0x141489a11: xor rdi, rax
    rdi = v5742;

    // 0x141489a18: mov rcx, rdi
    rcx = v5753;

    // 0x141489a1f: mov rdx, rdi
    rdx = v5753;

    // 0x141489a26: shr rdx, cl
    rdx = v5768;

    // 0x141489a34: mov rbx, rdx
    rbx = v5793;

    // 0x141489a3e: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3238;

    // 0x141489a51: sub rax, r14
    rax = t52;

    // 0x141489a5f: sub rbx, r14
    rbx = t53;

    // 0x141489a62: sub rbx, rax
    rbx = v5851;

    // 0x141489a6f: mov r12, r8
    r12 = v4438;

    // 0x141489a72: xor r12, r15
    r12 = t54;

    // 0x141489a75: imul r12, r15
    r12 = t55;

    // 0x141489a79: mov rcx, r12
    rcx = v5878;

    // 0x141489a7c: shr rcx, 0x3c
    rcx = t56;

    // 0x141489a80: mov r9, r12
    r9 = v5878;

    // 0x141489a83: shr r9, 0x20
    r9 = t57;

    // 0x141489a87: shr r9, cl
    r9 = t58;

    // 0x141489a94: add r11, rbx
    r11 = t59;

    // 0x141489a97: xor r9, r12
    r9 = t60;

    // 0x141489a9a: imul r9, r15
    r9 = t61;

    // 0x141489aa8: mov r15, r8
    r15 = v4438;

    // 0x141489aab: xor r15, rbx
    r15 = t62;

    // 0x141489aae: imul r15, rbx
    r15 = t63;

    // 0x141489ab2: mov rcx, r15
    rcx = v5939;

    // 0x141489ab5: shr rcx, 0x3c
    rcx = t64;

    // 0x141489ab9: mov r13, r15
    r13 = v5939;

    // 0x141489abc: shr r13, 0x20
    r13 = t65;

    // 0x141489ac0: shr r13, cl
    r13 = t66;

    // 0x141489ac3: xor r13, r15
    r13 = t67;

    // 0x141489ac6: imul r13, rbx
    r13 = t68;

    // 0x141489aca: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3384;

    // 0x141489ade: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3219;

    // 0x141489aec: add rdx, r14
    rdx = v5734;

    // 0x141489af9: sub rbx, rdx
    rbx = t69;

    // 0x141489b07: xor r9, r13
    r9 = t70;

    // 0x141489b25: mov r15, r8
    r15 = v4438;

    // 0x141489b28: mov rsi, r8
    rsi = v4438;

    // 0x141489b2b: xor r15, r9
    r15 = t71;

    // 0x141489b2e: imul r15, r9
    r15 = t72;

    // 0x141489b32: mov rcx, r15
    rcx = v6083;

    // 0x141489b35: shr rcx, 0x3c
    rcx = t73;

    // 0x141489b39: mov r12, r15
    r12 = v6083;

    // 0x141489b3c: shr r12, 0x20
    r12 = t74;

    // 0x141489b40: shr r12, cl
    r12 = t75;

    // 0x141489b4d: mov r10, qword ptr [rbp - 0x38]
    r10 = v3845;

    // 0x141489b51: mov r8, qword ptr [rbp - 0x58]
    r8 = v3639;

    // 0x141489b59: xor r12, r15
    r12 = t76;

    // 0x141489b5c: imul r12, r9
    r12 = t77;

    // 0x141489b60: xor r12, r13
    r12 = t78;

    // 0x141489b7e: mov r15, rsi
    r15 = v6074;

    // 0x141489b88: xor r15, r9
    r15 = t79;

    // 0x141489b8b: imul r15, r9
    r15 = t80;

    // 0x141489b8f: mov rcx, r15
    rcx = v6183;

    // 0x141489b92: shr rcx, 0x3c
    rcx = t81;

    // 0x141489b96: mov r12, r15
    r12 = v6183;

    // 0x141489b99: shr r12, 0x20
    r12 = t82;

    // 0x141489b9d: shr r12, cl
    r12 = t83;

    // 0x141489baa: mov r8, qword ptr [rbp - 0x90]
    r8 = v3802;

    // 0x141489bb9: xor r12, r15
    r12 = t84;

    // 0x141489bbc: imul r12, r9
    r12 = t85;

    // 0x141489bc0: xor r12, r13
    r12 = t86;

    // 0x141489bd0: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4323;

    // 0x141489bd7: mov r8, qword ptr [rbp - 0x10]
    r8 = v4366;

    // 0x141489be3: sete dil
    rdi = t87;

    // 0x141489bf5: xor rsi, r8
    rsi = t88;

    // 0x141489bf8: imul rsi, r8
    rsi = t89;

    // 0x141489bfc: mov rcx, rsi
    rcx = v6285;

    // 0x141489bff: shr rcx, 0x3c
    rcx = t90;

    // 0x141489c03: mov r12, rsi
    r12 = v6285;

    // 0x141489c06: shr r12, 0x20
    r12 = t91;

    // 0x141489c0a: shr r12, cl
    r12 = t92;

    // 0x141489c17: mov r9, qword ptr [rbp - 0x100]
    r9 = v4266;

    // 0x141489c1e: mov r10, qword ptr [rbp - 0xf8]
    r10 = v4787;

    // 0x141489c29: xor r12, rsi
    r12 = t93;

    // 0x141489c2c: imul r12, r8
    r12 = t94;

    // 0x141489c30: xor r12, r13
    r12 = t95;

    // 0x141489c33: sub r12, r14
    r12 = t96;

    // 0x141489c36: sub r12, rax
    r12 = v6349;

    // 0x141489c39: sub r12, r11
    r12 = v6357;

    // 0x141489c3c: sub r12, rbx
    r12 = v6365;

    // 0x141489c49: add rax, r12
    rax = t97;

    // 0x141489c4c: add rdx, qword ptr [rbp - 0xe8]
    rdx = t98;

    // 0x141489c53: add rdx, rbx
    rdx = v6391;

    // 0x141489c56: mov cl, byte ptr [rbp - 0x58]
    rcx = t99;

    // 0x141489c59: and cl, byte ptr [rbp - 0x68]
    rcx = t100;

    // 0x141489c5c: and cl, dil
    rcx = t101;

    // 0x141489c5f: movzx ecx, cl
    rcx = t102;

    // 0x141489c6c: mov r12, rcx
    r12 = v6427;

    // 0x141489c79: add rdx, rcx
    rdx = t103;

    // 0x141489c7c: add rdx, rax
    rdx = v6442;

    // 0x141489c8d: mov rax, qword ptr [rbp - 0x30]
    rax = v3823;

    // 0x141489cc2: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4410;

    // 0x141489cc9: mov rax, qword ptr [rbp - 0x70]
    rax = v4453;

    // 0x141489ccd: sub r10, rax
    r10 = t104;

    // 0x141489cd0: mov r8, qword ptr [rbp - 0x48]
    r8 = v5234;

    // 0x141489cd4: imul r8, r10
    r8 = t105;

    // 0x141489cd8: mov r11, r14
    r11 = v6509;

    // 0x141489cde: lea r9, [r8 + rax]
    r9 = t106;

    // 0x141489ce2: sub r11, r9
    r11 = t107;

    // 0x141489cea: sub r10, r8
    r10 = t108;

    // 0x141489ced: sub r10, r11
    r10 = v6558;

    // 0x141489cf0: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4436;

    // 0x141489d14: or rsi, qword ptr [rbp - 0x98]
    rsi = v3268;

    // 0x141489d1b: mov r15, rsi
    r15 = v6605;

    // 0x141489d1e: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6032;

    // 0x141489d22: or r15, rdi
    r15 = v6612;

    // 0x141489d25: mov rcx, r12
    rcx = v6438;

    // 0x141489d2f: or r15, r12
    r15 = v6616;

    // 0x141489d32: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5981;

    // 0x141489d39: or r15, rdx
    r15 = v6636;

    // 0x141489d3c: imul rax, r15
    rax = v6586;

    // 0x141489d40: mov r12, qword ptr [rbp - 0x38]
    r12 = v3845;

    // 0x141489d4e: sub r12, qword ptr [rbp - 0x70]
    r12 = t109;

    // 0x141489d52: sub r12, r8
    r12 = t110;

    // 0x141489d55: mov rax, r9
    rax = v6544;

    // 0x141489d58: add rax, r11
    rax = v6693;

    // 0x141489d5b: sub r12, r11
    r12 = v6685;

    // 0x141489d5e: mov r11, qword ptr [rbp - 0x50]
    r11 = v5655;

    // 0x141489d62: mov r8, r11
    r8 = v6711;

    // 0x141489d69: add rax, r8
    rax = v6695;

    // 0x141489d6c: sub r12, r8
    r12 = v6703;

    // 0x141489d6f: sub r10, r8
    r10 = v6566;

    // 0x141489d72: mov r9, qword ptr [rbp - 0x20]
    r9 = v5834;

    // 0x141489d7a: add rax, r12
    rax = v6719;

    // 0x141489d7d: sub r10, r12
    r10 = v6735;

    // 0x141489d80: or rcx, rdi
    rcx = v6614;

    // 0x141489d83: or rcx, rdx
    rcx = v6643;

    // 0x141489d8e: add r10, rax
    r10 = v6749;

    // 0x141489da2: mov rax, qword ptr [rbp - 0x30]
    rax = v3823;

    // 0x141489dc1: and r8, qword ptr [rbp - 0x168]
    r8 = t111;

    // 0x141489dc8: mov r12, qword ptr [rbp - 0x138]
    r12 = v4423;

    // 0x141489dcf: sub r12, r14
    r12 = t112;

    // 0x141489ddb: mov rax, rcx
    rax = v6884;

    // 0x141489dde: or rax, r11
    rax = v6891;

    // 0x141489de1: mov rdx, r11
    rdx = v6711;

    // 0x141489de4: mov r11, r12
    r11 = v6867;

    // 0x141489de7: imul r11, rax
    r11 = v6902;

    // 0x141489deb: mov rbx, rax
    rbx = v6893;

    // 0x141489df2: sub r8, r14
    r8 = t113;

    // 0x141489df5: add r14, r11
    r14 = t114;

    // 0x141489df8: sub r8, r11
    r8 = t115;

    // 0x141489dfb: sub r12, r11
    r12 = t116;

    // 0x141489e02: mov rdi, r9
    rdi = v6743;

    // 0x141489e05: add r14, r8
    r14 = v6929;

    // 0x141489e08: sub r12, r8
    r12 = v6945;

    // 0x141489e0b: mov r11, qword ptr [rbp - 0x38]
    r11 = v6772;

    // 0x141489e13: add r12, r14
    r12 = v6959;

    // 0x141489e16: mov r14, r12
    r14 = v6981;

    // 0x141489e19: mov r10, qword ptr [rbp - 0xf0]
    r10 = v6074;

    // 0x141489e20: mov r9, qword ptr [rbp - 0x10]
    r9 = v6257;

    // 0x141489e24: sub r10, r9
    r10 = t117;

    // 0x141489e27: imul r10, r15
    r10 = v6995;

    // 0x141489e2b: mov rax, qword ptr [rbp - 0x148]
    rax = v4440;

    // 0x141489e32: sub rax, r9
    rax = t118;

    // 0x141489e37: or rsi, r11
    rsi = v7017;

    // 0x141489e3a: imul rsi, rax
    rsi = v7009;

    // 0x141489e3e: add r10, r9
    r10 = t119;

    // 0x141489e41: add rsi, r9
    rsi = t120;

    // 0x141489e44: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2794;

    // 0x141489e4b: mov rax, qword ptr [rbp - 0x130]
    rax = v4679;

    // 0x141489e55: mov r8, r9
    r8 = v7055;

    // 0x141489e58: mov rbx, r9
    rbx = v7055;

    // 0x141489e5b: imul r8, qword ptr [rbp - 0x48]
    r8 = t121;

    // 0x141489e60: mov r9, rdx
    r9 = v6900;

    // 0x141489e63: or r9, qword ptr [rbp - 0x40]
    r9 = v5541;

    // 0x141489e6a: sub r13, r8
    r13 = t122;

    // 0x141489e71: lea rdx, [r8 + rax]
    rdx = t123;

    // 0x141489e75: mov r9, qword ptr [rbp - 0x80]
    r9 = v3749;

    // 0x141489e79: sub r9, rdx
    r9 = t124;

    // 0x141489e7c: add rdx, r13
    rdx = v7100;

    // 0x141489e7f: sub r9, r13
    r9 = v7104;

    // 0x141489e82: add r13, r8
    r13 = v7067;

    // 0x141489e85: sub rbx, r13
    rbx = t125;

    // 0x141489e8c: add rdx, r9
    rdx = v7112;

    // 0x141489e8f: sub rbx, r9
    rbx = v7136;

    // 0x141489e96: add rbx, rdx
    rbx = v7148;

    // 0x141489ea3: mov r13, qword ptr [rbp - 0x158]
    r13 = v4481;

    // 0x141489eaa: mov r8, r13
    r8 = v7178;

    // 0x141489ebb: mov rax, r13
    rax = v7178;

    // 0x141489ec5: add rdx, r8
    rdx = v7182;

    // 0x141489ec8: mov r15, qword ptr [rbp - 0xd8]
    r15 = v4468;

    // 0x141489ed3: add r9, rdx
    r9 = v7206;

    // 0x141489ed6: mov rdi, qword ptr [rbp - 0x108]
    rdi = v5496;

    // 0x141489ee4: mov r8, qword ptr [rbp - 0x30]
    r8 = v3823;

    // 0x141489ef6: mov rax, qword ptr [rbp - 0x28]
    rax = v3238;

    // 0x141489eff: mov r8, rax
    r8 = v7268;

    // 0x141489f09: mov rax, qword ptr [rbp - 0xb0]
    rax = v2673;

    // 0x141489f10: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6450;

    // 0x141489f17: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v6794;

    // 0x141489f26: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6658;

    // 0x141489f51: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3086;

    // 0x141489f68: mov r10, r14
    r10 = v7410;

    // 0x141489f6b: mov rcx, r14
    rcx = v7410;

    // 0x141489f83: mov rsi, r10
    rsi = v7432;

    // 0x141489f94: mov rax, r10
    rax = v7432;

    // 0x141489f9a: mov rbx, rax
    rbx = v7448;

    // 0x141489f9d: add rdx, rsi
    rdx = v7440;

    // 0x141489fa0: mov rsi, rcx
    rsi = v7419;

    // 0x141489fa3: mov rdi, r15
    rdi = v7214;

    // 0x141489faa: mov r8, rsi
    r8 = v7467;

    // 0x141489fb1: add r8, rdx
    r8 = v7455;

    // 0x141489fb4: add rbx, qword ptr [rbp - 0x80]
    rbx = v7190;

    // 0x141489fd3: mov rax, r13
    rax = v7178;

    // 0x141489fd6: mov r15, r13
    r15 = v7178;

    // 0x141489fdc: mov r9, rax
    r9 = v7513;

    // 0x141489fdf: add rdx, rcx
    rdx = v7503;

    // 0x141489fe6: add r11, rdx
    r11 = v7520;

    // 0x141489ff7: mov rax, r10
    rax = v7432;

    // 0x141489ffd: mov r10, rax
    r10 = v7548;

    // 0x14148a000: add rdx, r12
    rdx = v7540;

    // 0x14148a007: add rsi, rdx
    rsi = v7555;

    // 0x14148a00a: mov rax, qword ptr [rbp - 0xa0]
    rax = v3219;

    // 0x14148a011: mov r13, qword ptr [rbp - 0x10]
    r13 = v7239;

    // 0x14148a01c: add r9, r10
    r9 = v7553;

    // 0x14148a02a: add rbx, r9
    rbx = v7617;

    // 0x14148a030: mov cl, byte ptr [rbp - 0x14]
    rcx = t126;

    // 0x14148a033: and cl, byte ptr [rbp - 0x58]
    rcx = t127;

    // 0x14148a036: and cl, byte ptr [rbp - 0x68]
    rcx = t128;

    // 0x14148a039: movzx edi, cl
    rdi = t129;

    // 0x14148a042: mov rax, r15
    rax = v7511;

    // 0x14148a052: add rdx, r14
    rdx = v7664;

    // 0x14148a055: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4468;

    // 0x14148a060: add rcx, rdx
    rcx = v7677;

    // 0x14148a063: add rax, r10
    rax = v7553;

    // 0x14148a069: sub rax, r9
    rax = v7699;

    // 0x14148a06c: sbb rcx, r11
    rcx = v7707;

    // 0x14148a07b: add rax, rbx
    rax = v7621;

    // 0x14148a081: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2673;

    // 0x14148a0b8: mov rdx, qword ptr [rbp - 0x178]
    rdx = v4494;

    // 0x14148a0bf: mov rax, qword ptr [rbp - 0xc8]
    rax = v4436;

    // 0x14148a0c6: sub rdx, rax
    rdx = t130;

    // 0x14148a0c9: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6893;

    // 0x14148a0cd: imul rsi, rdx
    rsi = v7820;

    // 0x14148a0d4: add rax, rsi
    rax = t131;

    // 0x14148a0d7: sub rcx, rsi
    rcx = t132;

    // 0x14148a0da: sub rdx, rsi
    rdx = t133;

    // 0x14148a0e2: add rax, rcx
    rax = v7842;

    // 0x14148a0e5: sub rdx, rcx
    rdx = v7858;

    // 0x14148a0ed: add rdx, rax
    rdx = v7870;

    // 0x14148a101: mov r11, qword ptr [rbp - 0x180]
    r11 = v4520;

    // 0x14148a108: mov rcx, r11
    rcx = v7911;

    // 0x14148a119: mov rax, r11
    rax = v7911;

    // 0x14148a11f: mov r8, rax
    r8 = v7923;

    // 0x14148a122: add rdx, rcx
    rdx = v7915;

    // 0x14148a125: mov r15, qword ptr [rbp - 0x188]
    r15 = v4507;

    // 0x14148a130: add rsi, rdx
    rsi = v7930;

    // 0x14148a133: mov r14, qword ptr [rbp - 0xb8]
    r14 = v7410;

    // 0x14148a13a: mov rdi, r14
    rdi = v7952;

    // 0x14148a14b: mov r9, r14
    r9 = v7956;

    // 0x14148a15c: mov rax, r14
    rax = v7956;

    // 0x14148a162: mov rcx, rax
    rcx = v7972;

    // 0x14148a165: add rdx, r9
    rdx = v7964;

    // 0x14148a16c: mov r9, rdi
    r9 = v7987;

    // 0x14148a173: add r9, rdx
    r9 = v7979;

    // 0x14148a176: add rcx, r8
    rcx = v7928;

    // 0x14148a194: mov rax, r11
    rax = v7911;

    // 0x14148a19a: mov r8, rax
    r8 = v8031;

    // 0x14148a19d: add rdx, rsi
    rdx = v8023;

    // 0x14148a1a4: add r12, rdx
    r12 = v8038;

    // 0x14148a1b5: mov rax, r14
    rax = v7956;

    // 0x14148a1bb: mov rsi, rax
    rsi = v8066;

    // 0x14148a1be: add rdx, rbx
    rdx = v8058;

    // 0x14148a1c5: add rdi, rdx
    rdi = v8073;

    // 0x14148a1c8: add r8, rax
    r8 = v8066;

    // 0x14148a1ce: mov rax, qword ptr [rbp - 0x10]
    rax = v7579;

    // 0x14148a1da: add rcx, r8
    rcx = v8115;

    // 0x14148a1e4: mov rax, r11
    rax = v7911;

    // 0x14148a1f4: add rdx, r10
    rdx = v8135;

    // 0x14148a1fb: add r15, rdx
    r15 = v8148;

    // 0x14148a1fe: add rax, rsi
    rax = v8071;

    // 0x14148a204: sub rax, r8
    rax = v8168;

    // 0x14148a207: sbb r15, r12
    r15 = v8176;

    // 0x14148a20a: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7657;

    // 0x14148a216: add rax, rcx
    rax = v8119;

    // 0x14148a21c: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x14148a233: mov rcx, qword ptr [rbp - 0x170]
    rcx = v5053;

    // 0x14148a23a: mov rdx, qword ptr [rbp - 0x150]
    rdx = v5684;

    // 0x14148a241: sub rdx, rcx
    rdx = t134;

    // 0x14148a24e: add rax, rdx
    rax = t135;

    // 0x14148a251: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5655;

    // 0x14148a259: add rax, rcx
    rax = v8250;

    // 0x14148a25c: mov rdx, qword ptr [rbp - 0x140]
    rdx = v5793;

    // 0x14148a263: sub rdx, rax
    rdx = t136;

    // 0x14148a270: add rcx, rdx
    rcx = t137;

    // 0x14148a273: mov r9, qword ptr [rbp - 0x88]
    r9 = v5981;

    // 0x14148a27e: add rcx, rax
    rcx = v8278;

    // 0x14148a28b: sub rax, rcx
    rax = t138;

    // 0x14148a28e: add rcx, qword ptr [rbp - 0xe8]
    rcx = t139;

    // 0x14148a29f: add rdx, rcx
    rdx = t140;

    // 0x14148a2a2: mov r10, qword ptr [rbp - 0x60]
    r10 = v6032;

    // 0x14148a2aa: add rdx, rax
    rdx = v8340;

    // 0x14148a2bf: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5234;

    // 0x14148a2c3: imul rax, rcx
    rax = t141;

    // 0x14148a2d1: imul rdx, rcx
    rdx = t142;

    // 0x14148a2df: add rcx, rdx
    rcx = t143;

    // 0x14148a2e7: sub rdx, rcx
    rdx = v8383;

    // 0x14148a2f4: add rsi, rdx
    rsi = t144;

    // 0x14148a2fb: sub rdx, rsi
    rdx = v8401;

    // 0x14148a308: add rdi, rdx
    rdi = t145;

    // 0x14148a310: sub rdx, rdi
    rdx = v8423;

    // 0x14148a31d: add r8, rdx
    r8 = t146;

    // 0x14148a324: sub rdx, r8
    rdx = v8445;

    // 0x14148a331: add r9, rdx
    r9 = t147;

    // 0x14148a334: add r9, 0x618ea
    r9 = t148;

    // 0x14148a33f: sub rdx, r9
    rdx = v8467;

    // 0x14148a34c: add r10, rdx
    r10 = t149;

    // 0x14148a357: add rax, qword ptr [rbp - 0xe0]
    rax = t150;

    // 0x14148a35e: add rax, rcx
    rax = v8519;

    // 0x14148a361: add rax, rsi
    rax = v8527;

    // 0x14148a364: add rax, rdi
    rax = v8535;

    // 0x14148a367: add rax, r8
    rax = v8543;

    // 0x14148a36a: add rax, r9
    rax = v8551;

    // 0x14148a36d: add rax, r10
    rax = v8559;

    // 0x14148a37a: add rcx, rax
    rcx = t151;

    // 0x14148a37d: add rcx, qword ptr [rbp - 0x78]
    rcx = t152;

    // 0x14148a388: pop rbp
    rbp = v2057;

    // 0x1403a2c5f: mov rsp, r12
    rsp = v8226;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7299;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6989;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7323;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7035;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7043;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7168;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v7890;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a2c6f: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t153;
    *(uint8_t*)0x7fff001fee4e = t154;
    *(uint8_t*)0x7fff001fee4d = t155;
    *(uint8_t*)0x7fff001fee4c = t156;
    *(uint8_t*)0x7fff001fee4b = t157;
    *(uint8_t*)0x7fff001fee4a = t158;
    *(uint8_t*)0x7fff001fee49 = t159;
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
    *(uint8_t*)0x7fff001fee77 = t160;
    *(uint8_t*)0x7fff001fee76 = t161;
    *(uint8_t*)0x7fff001fee75 = t162;
    *(uint8_t*)0x7fff001fee74 = t163;
    *(uint8_t*)0x7fff001fee73 = t164;
    *(uint8_t*)0x7fff001fee72 = t165;
    *(uint8_t*)0x7fff001fee71 = t166;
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
    *(uint8_t*)0x7fff001fee97 = t167;
    *(uint8_t*)0x7fff001fee96 = t168;
    *(uint8_t*)0x7fff001fee95 = t169;
    *(uint8_t*)0x7fff001fee94 = t170;
    *(uint8_t*)0x7fff001fee93 = t171;
    *(uint8_t*)0x7fff001fee92 = t172;
    *(uint8_t*)0x7fff001fee91 = t173;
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
    *(uint8_t*)0x7fff001feecf = t174;
    *(uint8_t*)0x7fff001feece = t175;
    *(uint8_t*)0x7fff001feecd = t176;
    *(uint8_t*)0x7fff001feecc = t177;
    *(uint8_t*)0x7fff001feecb = t178;
    *(uint8_t*)0x7fff001feeca = t179;
    *(uint8_t*)0x7fff001feec9 = t180;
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
    *(uint8_t*)0x7fff001fee27 = t181;
    *(uint8_t*)0x7fff001fee26 = t182;
    *(uint8_t*)0x7fff001fee25 = t183;
    *(uint8_t*)0x7fff001fee24 = t184;
    *(uint8_t*)0x7fff001fee23 = t185;
    *(uint8_t*)0x7fff001fee22 = t186;
    *(uint8_t*)0x7fff001fee21 = t187;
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
    *(uint8_t*)0x7fff001fef2f = t188;
    *(uint8_t*)0x7fff001fef2e = t189;
    *(uint8_t*)0x7fff001fef2d = t190;
    *(uint8_t*)0x7fff001fef2c = t191;
    *(uint8_t*)0x7fff001fef2b = t192;
    *(uint8_t*)0x7fff001fef2a = t193;
    *(uint8_t*)0x7fff001fef29 = t194;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t195;
    *(uint8_t*)0x7fff001fef3e = t196;
    *(uint8_t*)0x7fff001fef3d = t197;
    *(uint8_t*)0x7fff001fef3c = t198;
    *(uint8_t*)0x7fff001fef3b = t199;
    *(uint8_t*)0x7fff001fef3a = t200;
    *(uint8_t*)0x7fff001fef39 = t201;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t202;
    *(uint8_t*)0x7fff001fef46 = t203;
    *(uint8_t*)0x7fff001fef45 = t204;
    *(uint8_t*)0x7fff001fef44 = t205;
    *(uint8_t*)0x7fff001fef43 = t206;
    *(uint8_t*)0x7fff001fef42 = t207;
    *(uint8_t*)0x7fff001fef41 = t208;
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
    *(uint8_t*)0x7fff001fef67 = t209;
    *(uint8_t*)0x7fff001fef66 = t210;
    *(uint8_t*)0x7fff001fef65 = t211;
    *(uint8_t*)0x7fff001fef64 = t212;
    *(uint8_t*)0x7fff001fef63 = t213;
    *(uint8_t*)0x7fff001fef62 = t214;
    *(uint8_t*)0x7fff001fef61 = t215;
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
    *(uint8_t*)0x7fff001fef97 = t216;
    *(uint8_t*)0x7fff001fef96 = t217;
    *(uint8_t*)0x7fff001fef95 = t218;
    *(uint8_t*)0x7fff001fef94 = t219;
    *(uint8_t*)0x7fff001fef93 = t220;
    *(uint8_t*)0x7fff001fef92 = t221;
    *(uint8_t*)0x7fff001fef91 = t222;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t223;
    *(uint8_t*)0x7fff001fef9e = t224;
    *(uint8_t*)0x7fff001fef9d = t225;
    *(uint8_t*)0x7fff001fef9c = t226;
    *(uint8_t*)0x7fff001fef9b = t227;
    *(uint8_t*)0x7fff001fef9a = t228;
    *(uint8_t*)0x7fff001fef99 = t229;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t230;
    *(uint8_t*)0x7fff001fefb6 = t231;
    *(uint8_t*)0x7fff001fefb5 = t232;
    *(uint8_t*)0x7fff001fefb4 = t233;
    *(uint8_t*)0x7fff001fefb3 = t234;
    *(uint8_t*)0x7fff001fefb2 = t235;
    *(uint8_t*)0x7fff001fefb1 = t236;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x14044fa6c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14018a4bc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14018a4cd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141489053: push rbp
    *(uint8_t*)0x7fff001fee37 = t209;
    *(uint8_t*)0x7fff001fee36 = t210;
    *(uint8_t*)0x7fff001fee35 = t211;
    *(uint8_t*)0x7fff001fee34 = t212;
    *(uint8_t*)0x7fff001fee33 = t213;
    *(uint8_t*)0x7fff001fee32 = t214;
    *(uint8_t*)0x7fff001fee31 = t215;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14148906e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2794;

    // 0x141489117: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141489120: mov dword ptr [rbp - 0xbc], edx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint32_t*)0x7fff001fed74 = 0x1;

    // 0x141489136: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v2897;

    // 0x14148915c: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x4;
    *(uint8_t*)0x7fff001fedce = 0x10;
    *(uint8_t*)0x7fff001fedcd = 0x3a;
    *(uint8_t*)0x7fff001fedcc = 0x40;
    *(uint8_t*)0x7fff001fedcb = 0x1c;
    *(uint8_t*)0x7fff001fedca = 0x23;
    *(uint8_t*)0x7fff001fedc9 = 0x83;
    *(uint64_t*)0x7fff001fedc8 = v2935;

    // 0x14148916f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141489178: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v3086;

    // 0x1414891bb: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414891c6: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = 0x1;
    *(uint32_t*)0x7fff001fed70 = 0x1;

    // 0x1414891e3: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x4d6fbca099192578;

    // 0x1414891f9: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xb2310f166f84270a;

    // 0x141489200: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3238;

    // 0x141489210: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xb2310f166f842709;

    // 0x14148921a: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v3268;

    // 0x14148924a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3342;

    // 0x141489289: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3426;

    // 0x1414892c5: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3508;

    // 0x1414892de: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3536;

    // 0x1414892f5: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = 0x90;
    *(uint8_t*)0x7fff001feca6 = 0xfd;
    *(uint8_t*)0x7fff001feca5 = 0xca;
    *(uint8_t*)0x7fff001feca4 = 0x8a;
    *(uint8_t*)0x7fff001feca3 = 0x1a;
    *(uint8_t*)0x7fff001feca2 = 0x37;
    *(uint8_t*)0x7fff001feca1 = 0x3f;
    *(uint64_t*)0x7fff001feca0 = v3559;

    // 0x141489331: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xb8;
    *(uint8_t*)0x7fff001fedde = 0x69;
    *(uint8_t*)0x7fff001feddd = 0x81;
    *(uint8_t*)0x7fff001feddc = 0x2;
    *(uint8_t*)0x7fff001feddb = 0x5d;
    *(uint8_t*)0x7fff001fedda = 0x5c;
    *(uint8_t*)0x7fff001fedd9 = 0xb6;
    *(uint64_t*)0x7fff001fedd8 = v3639;

    // 0x141489377: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = t237;
    *(uint8_t*)0x7fff001fecce = t238;
    *(uint8_t*)0x7fff001feccd = t239;
    *(uint8_t*)0x7fff001feccc = t240;
    *(uint8_t*)0x7fff001feccb = t241;
    *(uint8_t*)0x7fff001fecca = t242;
    *(uint8_t*)0x7fff001fecc9 = t243;
    *(uint64_t*)0x7fff001fecc8 = v3736;

    // 0x141489381: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t244;
    *(uint8_t*)0x7fff001fedb6 = t245;
    *(uint8_t*)0x7fff001fedb5 = t246;
    *(uint8_t*)0x7fff001fedb4 = t247;
    *(uint8_t*)0x7fff001fedb3 = t248;
    *(uint8_t*)0x7fff001fedb2 = t249;
    *(uint8_t*)0x7fff001fedb1 = t250;
    *(uint64_t*)0x7fff001fedb0 = v3749;

    // 0x141489390: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v3784;

    // 0x141489397: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3802;

    // 0x1414893ae: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0xee;
    *(uint8_t*)0x7fff001fecd6 = 0x6a;
    *(uint8_t*)0x7fff001fecd5 = 0xad;
    *(uint8_t*)0x7fff001fecd4 = 0xb2;
    *(uint8_t*)0x7fff001fecd3 = 0x24;
    *(uint8_t*)0x7fff001fecd2 = 0x95;
    *(uint8_t*)0x7fff001fecd1 = 0xe4;
    *(uint64_t*)0x7fff001fecd0 = v3825;

    // 0x1414893c2: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3845;

    // 0x1414893d3: mov dword ptr [rbp - 0x14], eax
    *(uint8_t*)0x7fff001fee1f = 0xb5;
    *(uint8_t*)0x7fff001fee1e = 0xe4;
    *(uint8_t*)0x7fff001fee1d = 0xbe;
    *(uint32_t*)0x7fff001fee1c = 0xb5e4be7c;

    // 0x1414893e0: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xee78f1df9f550151;

    // 0x1414893e3: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1414893f3: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xee78f1df9f550152;

    // 0x1414893fc: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v3494;

    // 0x14148944d: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3919;

    // 0x141489461: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3384;

    // 0x14148947a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4070;

    // 0x141489498: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x41;
    *(uint8_t*)0x7fff001fee06 = 0x98;
    *(uint8_t*)0x7fff001fee05 = 0xd6;
    *(uint8_t*)0x7fff001fee04 = 0x6b;
    *(uint8_t*)0x7fff001fee03 = 0x29;
    *(uint8_t*)0x7fff001fee02 = 0x3e;
    *(uint8_t*)0x7fff001fee01 = 0xb7;
    *(uint64_t*)0x7fff001fee00 = v3823;

    // 0x141489504: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3219;

    // 0x141489512: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0xc0;
    *(uint8_t*)0x7fff001fed36 = 0x56;
    *(uint8_t*)0x7fff001fed35 = 0x1c;
    *(uint8_t*)0x7fff001fed34 = 0xb;
    *(uint8_t*)0x7fff001fed33 = 0x1e;
    *(uint8_t*)0x7fff001fed32 = 0x6d;
    *(uint8_t*)0x7fff001fed31 = 0xe4;
    *(uint64_t*)0x7fff001fed30 = v4266;

    // 0x14148954d: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xec;
    *(uint64_t*)0x7fff001fed10 = v4323;

    // 0x141489575: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4366;

    // 0x141489582: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x4a;
    *(uint8_t*)0x7fff001fed4e = 0x95;
    *(uint8_t*)0x7fff001fed4d = 0xcb;
    *(uint8_t*)0x7fff001fed4c = 0x2b;
    *(uint8_t*)0x7fff001fed4b = 0x94;
    *(uint8_t*)0x7fff001fed4a = 0x1b;
    *(uint8_t*)0x7fff001fed49 = 0x83;
    *(uint64_t*)0x7fff001fed48 = v4397;

    // 0x14148958e: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t251;
    *(uint8_t*)0x7fff001fed8e = t252;
    *(uint8_t*)0x7fff001fed8d = t253;
    *(uint8_t*)0x7fff001fed8c = t254;
    *(uint8_t*)0x7fff001fed8b = t255;
    *(uint8_t*)0x7fff001fed8a = t256;
    *(uint8_t*)0x7fff001fed89 = t257;
    *(uint64_t*)0x7fff001fed88 = v4410;

    // 0x14148959a: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t258;
    *(uint8_t*)0x7fff001fecfe = t259;
    *(uint8_t*)0x7fff001fecfd = t260;
    *(uint8_t*)0x7fff001fecfc = t261;
    *(uint8_t*)0x7fff001fecfb = t262;
    *(uint8_t*)0x7fff001fecfa = t263;
    *(uint8_t*)0x7fff001fecf9 = t264;
    *(uint64_t*)0x7fff001fecf8 = v4423;

    // 0x1414895b6: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t265;
    *(uint8_t*)0x7fff001fecee = t266;
    *(uint8_t*)0x7fff001feced = t267;
    *(uint8_t*)0x7fff001fecec = t268;
    *(uint8_t*)0x7fff001feceb = t269;
    *(uint8_t*)0x7fff001fecea = t270;
    *(uint8_t*)0x7fff001fece9 = t271;
    *(uint64_t*)0x7fff001fece8 = v4440;

    // 0x1414895c5: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t272;
    *(uint8_t*)0x7fff001fedc6 = t273;
    *(uint8_t*)0x7fff001fedc5 = t274;
    *(uint8_t*)0x7fff001fedc4 = t275;
    *(uint8_t*)0x7fff001fedc3 = t276;
    *(uint8_t*)0x7fff001fedc2 = t277;
    *(uint8_t*)0x7fff001fedc1 = t278;
    *(uint64_t*)0x7fff001fedc0 = v4453;

    // 0x1414895d9: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4468;

    // 0x1414895e8: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4481;

    // 0x1414895f7: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t279;
    *(uint8_t*)0x7fff001fecbe = t280;
    *(uint8_t*)0x7fff001fecbd = t281;
    *(uint8_t*)0x7fff001fecbc = t282;
    *(uint8_t*)0x7fff001fecbb = t283;
    *(uint8_t*)0x7fff001fecba = t284;
    *(uint8_t*)0x7fff001fecb9 = t285;
    *(uint64_t*)0x7fff001fecb8 = v4494;

    // 0x141489606: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4507;

    // 0x141489615: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4520;

    // 0x14148962a: mov qword ptr [rdi + rsi], rcx
    *(uint8_t*)0x7fff001fec9f = t286;
    *(uint8_t*)0x7fff001fec9e = t287;
    *(uint8_t*)0x7fff001fec9d = t288;
    *(uint8_t*)0x7fff001fec9c = t289;
    *(uint8_t*)0x7fff001fec9b = t290;
    *(uint8_t*)0x7fff001fec9a = t291;
    *(uint8_t*)0x7fff001fec99 = t292;
    *(uint64_t*)0x7fff001fec98 = v4466;

    // 0x14148966e: cmp rbx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x141489677: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414896b1: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0xe1;
    *(uint8_t*)0x7fff001fed06 = 0x9d;
    *(uint8_t*)0x7fff001fed05 = 0x4d;
    *(uint8_t*)0x7fff001fed04 = 0x24;
    *(uint8_t*)0x7fff001fed03 = 0x66;
    *(uint8_t*)0x7fff001fed02 = 0x3f;
    *(uint8_t*)0x7fff001fed01 = 0xcc;
    *(uint64_t*)0x7fff001fed00 = v4679;

    // 0x1414896eb: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0xe1;
    *(uint8_t*)0x7fff001fed3e = 0x9d;
    *(uint8_t*)0x7fff001fed3d = 0x4d;
    *(uint8_t*)0x7fff001fed3c = 0x24;
    *(uint8_t*)0x7fff001fed3b = 0x66;
    *(uint8_t*)0x7fff001fed3a = 0x3f;
    *(uint8_t*)0x7fff001fed39 = 0xcc;
    *(uint64_t*)0x7fff001fed38 = v4787;

    // 0x141489765: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x1414897cc: mov qword ptr [rbp - 0x170], r13
    *(uint8_t*)0x7fff001fecc7 = t293;
    *(uint8_t*)0x7fff001fecc6 = t294;
    *(uint8_t*)0x7fff001fecc5 = t295;
    *(uint8_t*)0x7fff001fecc4 = t296;
    *(uint8_t*)0x7fff001fecc3 = t297;
    *(uint8_t*)0x7fff001fecc2 = t298;
    *(uint8_t*)0x7fff001fecc1 = t299;
    *(uint64_t*)0x7fff001fecc0 = v5053;

    // 0x14148981f: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001fec9f = t300;
    *(uint8_t*)0x7fff001fec9e = t301;
    *(uint8_t*)0x7fff001fec9d = t302;
    *(uint8_t*)0x7fff001fec9c = t303;
    *(uint8_t*)0x7fff001fec9b = t304;
    *(uint8_t*)0x7fff001fec9a = t305;
    *(uint8_t*)0x7fff001fec99 = t306;
    *(uint64_t*)0x7fff001fec98 = v5139;

    // 0x141489839: cmp r13, rax
    *(bytes<0>*)<sym> = t307;

    // 0x141489867: and r12d, ebx
    *(bytes<0>*)<sym> = t308;

    // 0x14148986d: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = t309;
    *(uint8_t*)0x7fff001fedee = t310;
    *(uint8_t*)0x7fff001feded = t311;
    *(uint8_t*)0x7fff001fedec = t312;
    *(uint8_t*)0x7fff001fedeb = t313;
    *(uint8_t*)0x7fff001fedea = t314;
    *(uint8_t*)0x7fff001fede9 = t315;
    *(uint64_t*)0x7fff001fede8 = v5234;

    // 0x1414898b7: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x9;
    *(uint8_t*)0x7fff001fed26 = 0x58;
    *(uint8_t*)0x7fff001fed25 = 0x3f;
    *(uint8_t*)0x7fff001fed24 = 0x2d;
    *(uint8_t*)0x7fff001fed23 = 0x15;
    *(uint8_t*)0x7fff001fed22 = 0x35;
    *(uint8_t*)0x7fff001fed21 = 0x68;
    *(uint64_t*)0x7fff001fed20 = v5325;

    // 0x1414898fa: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v4436;

    // 0x141489929: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x53;
    *(uint8_t*)0x7fff001fed1e = 0x40;
    *(uint8_t*)0x7fff001fed1d = 0x4b;
    *(uint8_t*)0x7fff001fed1c = 0xcc;
    *(uint8_t*)0x7fff001fed1b = 0x6a;
    *(uint8_t*)0x7fff001fed1a = 0x8b;
    *(uint8_t*)0x7fff001fed19 = 0x82;
    *(uint64_t*)0x7fff001fed18 = v5456;

    // 0x14148994a: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xfb;
    *(uint8_t*)0x7fff001fed2e = 0xad;
    *(uint8_t*)0x7fff001fed2d = 0x1d;
    *(uint8_t*)0x7fff001fed2c = 0x3;
    *(uint8_t*)0x7fff001fed2b = 0xe9;
    *(uint8_t*)0x7fff001fed2a = 0x5;
    *(uint8_t*)0x7fff001fed29 = 0xb2;
    *(uint64_t*)0x7fff001fed28 = v5496;

    // 0x14148995f: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x5a;

    // 0x14148996f: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5541;

    // 0x1414899ca: mov qword ptr [rcx + rdx], r11
    *(uint64_t*)0x7fff001fec98 = v5642;

    // 0x1414899d1: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5655;

    // 0x1414899df: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0xac;
    *(uint8_t*)0x7fff001fece6 = 0x76;
    *(uint8_t*)0x7fff001fece5 = 0xcb;
    *(uint8_t*)0x7fff001fece4 = 0xec;
    *(uint8_t*)0x7fff001fece3 = 0x73;
    *(uint8_t*)0x7fff001fece2 = 0x6b;
    *(uint8_t*)0x7fff001fece1 = 0x6d;
    *(uint64_t*)0x7fff001fece0 = v5684;

    // 0x141489a37: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0xae;
    *(uint8_t*)0x7fff001fecf6 = 0x2a;
    *(uint8_t*)0x7fff001fecf5 = 0x8c;
    *(uint8_t*)0x7fff001fecf4 = 0x21;
    *(uint8_t*)0x7fff001fecf3 = 0x63;
    *(uint8_t*)0x7fff001fecf2 = 0xa0;
    *(uint8_t*)0x7fff001fecf1 = 0x8f;
    *(uint64_t*)0x7fff001fecf0 = v5793;

    // 0x141489a57: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5834;

    // 0x141489ad3: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5981;

    // 0x141489aff: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6032;

    // 0x141489b14: cmp r9, rcx
    *(bytes<0>*)<sym> = t316;

    // 0x141489b55: mov qword ptr [rcx + r8], r10
    *(uint8_t*)0x7fff001fec9f = 0x7d;
    *(uint8_t*)0x7fff001fec9e = 0x1;
    *(uint8_t*)0x7fff001fec9d = 0xba;
    *(uint8_t*)0x7fff001fec9c = 0x76;
    *(uint64_t*)0x7fff001fec98 = v6114;

    // 0x141489b6d: cmp r12, rcx
    *(bytes<0>*)<sym> = t317;

    // 0x141489b81: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t318;
    *(uint8_t*)0x7fff001fed46 = t319;
    *(uint8_t*)0x7fff001fed45 = t320;
    *(uint8_t*)0x7fff001fed44 = t321;
    *(uint8_t*)0x7fff001fed43 = t322;
    *(uint8_t*)0x7fff001fed42 = t323;
    *(uint8_t*)0x7fff001fed41 = t324;
    *(uint64_t*)0x7fff001fed40 = v6074;

    // 0x141489bb5: mov dword ptr [rcx + r8], r10d
    *(uint8_t*)0x7fff001fec9b = 0xb5;
    *(uint8_t*)0x7fff001fec9a = 0xe4;
    *(uint8_t*)0x7fff001fec99 = 0xbe;
    *(uint32_t*)0x7fff001fec98 = 0xb5e4be7c;

    // 0x141489bcd: cmp r12, rcx
    *(bytes<0>*)<sym> = t325;

    // 0x141489bdf: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6257;

    // 0x141489be7: mov byte ptr [rbp - 0x14], dil
    *(uint8_t*)0x7fff001fee1c = t326;
    *(uint8_t*)0x7fff001fee1c = t326;

    // 0x141489c25: mov qword ptr [rcx + r9], r10
    *(uint8_t*)0x7fff001ff00f = 0xe1;
    *(uint8_t*)0x7fff001ff00e = 0x9d;
    *(uint8_t*)0x7fff001ff00d = 0x4d;
    *(uint8_t*)0x7fff001ff00c = 0x24;
    *(uint8_t*)0x7fff001ff00b = 0x66;
    *(uint8_t*)0x7fff001ff00a = 0x3f;
    *(uint8_t*)0x7fff001ff009 = 0xcc;
    *(uint64_t*)0x7fff001ff008 = v6318;

    // 0x141489c5f: movzx ecx, cl
    *(bytes<0>*)<sym> = t327;
    *(bytes<0>*)<sym> = t328;

    // 0x141489c7f: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t329;
    *(uint8_t*)0x7fff001fedbe = t330;
    *(uint8_t*)0x7fff001fedbd = t331;
    *(uint8_t*)0x7fff001fedbc = t332;
    *(uint8_t*)0x7fff001fedbb = t333;
    *(uint8_t*)0x7fff001fedba = t334;
    *(uint8_t*)0x7fff001fedb9 = t335;
    *(uint64_t*)0x7fff001fedb8 = v6450;

    // 0x141489d28: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6438;

    // 0x141489d47: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x60;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x4;
    *(uint64_t*)0x7fff001fed98 = v6658;

    // 0x141489d86: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6772;

    // 0x141489d91: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t336;
    *(uint8_t*)0x7fff001fed8e = t337;
    *(uint8_t*)0x7fff001fed8d = t338;
    *(uint8_t*)0x7fff001fed8c = t339;
    *(uint8_t*)0x7fff001fed8b = t340;
    *(uint8_t*)0x7fff001fed8a = t341;
    *(uint8_t*)0x7fff001fed89 = t342;
    *(uint64_t*)0x7fff001fed88 = v6794;

    // 0x141489dee: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6893;

    // 0x141489ec1: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7190;

    // 0x141489eec: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v7239;

    // 0x141489f14: mov qword ptr [rax], rdi
    *(uint8_t*)0x7fff001fee47 = t343;
    *(uint8_t*)0x7fff001fee46 = t344;
    *(uint8_t*)0x7fff001fee45 = t345;
    *(uint8_t*)0x7fff001fee44 = t346;
    *(uint8_t*)0x7fff001fee43 = t347;
    *(uint8_t*)0x7fff001fee42 = t348;
    *(uint8_t*)0x7fff001fee41 = t349;
    *(uint64_t*)0x7fff001fee40 = v7286;

    // 0x141489f1e: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t350;
    *(uint8_t*)0x7fff001fee4e = t351;
    *(uint8_t*)0x7fff001fee4d = t352;
    *(uint8_t*)0x7fff001fee4c = t353;
    *(uint8_t*)0x7fff001fee4b = t354;
    *(uint8_t*)0x7fff001fee4a = t355;
    *(uint8_t*)0x7fff001fee49 = t356;
    *(uint64_t*)0x7fff001fee48 = v7299;

    // 0x141489f22: mov qword ptr [rax + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t357;
    *(uint8_t*)0x7fff001fee76 = t358;
    *(uint8_t*)0x7fff001fee75 = t359;
    *(uint8_t*)0x7fff001fee74 = t360;
    *(uint8_t*)0x7fff001fee73 = t361;
    *(uint8_t*)0x7fff001fee72 = t362;
    *(uint8_t*)0x7fff001fee71 = t363;
    *(uint64_t*)0x7fff001fee70 = v6989;

    // 0x141489f2d: mov qword ptr [rax + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7323;

    // 0x141489f31: mov qword ptr [rax + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t364;
    *(uint8_t*)0x7fff001feece = t365;
    *(uint8_t*)0x7fff001feecd = t366;
    *(uint8_t*)0x7fff001feecc = t367;
    *(uint8_t*)0x7fff001feecb = t368;
    *(uint8_t*)0x7fff001feeca = t369;
    *(uint8_t*)0x7fff001feec9 = t370;
    *(uint64_t*)0x7fff001feec8 = v7035;

    // 0x141489f38: mov qword ptr [rax + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t371;
    *(uint8_t*)0x7fff001fef2e = t372;
    *(uint8_t*)0x7fff001fef2d = t373;
    *(uint8_t*)0x7fff001fef2c = t374;
    *(uint8_t*)0x7fff001fef2b = t375;
    *(uint8_t*)0x7fff001fef2a = t376;
    *(uint8_t*)0x7fff001fef29 = t377;
    *(uint64_t*)0x7fff001fef28 = v7043;

    // 0x141489f3f: mov qword ptr [rax + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t378;
    *(uint8_t*)0x7fff001fef36 = t379;
    *(uint8_t*)0x7fff001fef35 = t380;
    *(uint8_t*)0x7fff001fef34 = t381;
    *(uint8_t*)0x7fff001fef33 = t382;
    *(uint8_t*)0x7fff001fef32 = t383;
    *(uint8_t*)0x7fff001fef31 = t384;
    *(uint64_t*)0x7fff001fef30 = v7168;

    // 0x141489f6e: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7410;

    // 0x14148a018: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7579;

    // 0x14148a039: movzx edi, cl
    *(bytes<0>*)<sym> = t385;
    *(bytes<0>*)<sym> = t386;

    // 0x14148a06f: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7657;

    // 0x14148a088: mov qword ptr [r13 + 0x168], rcx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7758;

    // 0x14148a08f: mov qword ptr [r13 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7750;

    // 0x14148a0f0: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t387;
    *(uint8_t*)0x7fff001fefb6 = t388;
    *(uint8_t*)0x7fff001fefb5 = t389;
    *(uint8_t*)0x7fff001fefb4 = t390;
    *(uint8_t*)0x7fff001fefb3 = t391;
    *(uint8_t*)0x7fff001fefb2 = t392;
    *(uint8_t*)0x7fff001fefb1 = t393;
    *(uint64_t*)0x7fff001fefb0 = v7890;

    // 0x14148a223: mov qword ptr [r12 + 0x180], r15
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8218;

    // 0x14148a22b: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v8210;

    // 0x14148a2ad: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t394;
    *(uint8_t*)0x7fff001fefde = t395;
    *(uint8_t*)0x7fff001fefdd = t396;
    *(uint8_t*)0x7fff001fefdc = t397;
    *(uint8_t*)0x7fff001fefdb = t398;
    *(uint8_t*)0x7fff001fefda = t399;
    *(uint8_t*)0x7fff001fefd9 = t400;
    *(uint64_t*)0x7fff001fefd8 = v8354;

    // 0x1403a2c62: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x2c;
    *(uint64_t*)0x7fff001fee38 = 0x1403a2c67;

    // 0x1403a2c6f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x2c;
    *(uint64_t*)0x7fff001feff8 = 0x1403a2c73;

    // 0xe19d4d24663fccee: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t401;
    *(uint8_t*)0xe19d4d24663fccee = t401;

    // 0xe19d4d24663fccf0: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t402;
    *(uint8_t*)0xe19d4d24663fccee = t402;

    // 0xe19d4d24663fccf2: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t403;
    *(uint8_t*)0xe19d4d24663fccee = t403;

    // 0xe19d4d24663fccf4: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t404;
    *(uint8_t*)0xe19d4d24663fccee = t404;

    // 0xe19d4d24663fccf6: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t405;
    *(uint8_t*)0xe19d4d24663fccee = t405;

    // 0xe19d4d24663fccf8: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t406;
    *(uint8_t*)0xe19d4d24663fccee = t406;

    // 0xe19d4d24663fccfa: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t407;
    *(uint8_t*)0xe19d4d24663fccee = t407;

    // 0xe19d4d24663fccfc: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t408;
    *(uint8_t*)0xe19d4d24663fccee = t408;

    // 0xe19d4d24663fccfe: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t409;
    *(uint8_t*)0xe19d4d24663fccee = t409;

    // 0xe19d4d24663fcd00: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t410;
    *(uint8_t*)0xe19d4d24663fccee = t410;

    // 0xe19d4d24663fcd02: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t411;
    *(uint8_t*)0xe19d4d24663fccee = t411;

    // 0xe19d4d24663fcd04: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t412;
    *(uint8_t*)0xe19d4d24663fccee = t412;

    // 0xe19d4d24663fcd06: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t413;
    *(uint8_t*)0xe19d4d24663fccee = t413;

    // 0xe19d4d24663fcd08: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t414;
    *(uint8_t*)0xe19d4d24663fccee = t414;

    // 0xe19d4d24663fcd0a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t415;
    *(uint8_t*)0xe19d4d24663fccee = t415;

    // 0xe19d4d24663fcd0c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t416;
    *(uint8_t*)0xe19d4d24663fccee = t416;

    // 0xe19d4d24663fcd0e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t417;
    *(uint8_t*)0xe19d4d24663fccee = t417;

    // 0xe19d4d24663fcd10: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t418;
    *(uint8_t*)0xe19d4d24663fccee = t418;

    // 0xe19d4d24663fcd12: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t419;
    *(uint8_t*)0xe19d4d24663fccee = t419;

    // 0xe19d4d24663fcd14: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t420;
    *(uint8_t*)0xe19d4d24663fccee = t420;

    // 0xe19d4d24663fcd16: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t421;
    *(uint8_t*)0xe19d4d24663fccee = t421;

    // 0xe19d4d24663fcd18: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t422;
    *(uint8_t*)0xe19d4d24663fccee = t422;

    // 0xe19d4d24663fcd1a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t423;
    *(uint8_t*)0xe19d4d24663fccee = t423;

    // 0xe19d4d24663fcd1c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t424;
    *(uint8_t*)0xe19d4d24663fccee = t424;

    // 0xe19d4d24663fcd1e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t425;
    *(uint8_t*)0xe19d4d24663fccee = t425;

    // 0xe19d4d24663fcd20: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t426;
    *(uint8_t*)0xe19d4d24663fccee = t426;

    // 0xe19d4d24663fcd22: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t427;
    *(uint8_t*)0xe19d4d24663fccee = t427;

    // 0xe19d4d24663fcd24: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t428;
    *(uint8_t*)0xe19d4d24663fccee = t428;

    // 0xe19d4d24663fcd26: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t429;
    *(uint8_t*)0xe19d4d24663fccee = t429;

    // 0xe19d4d24663fcd28: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t430;
    *(uint8_t*)0xe19d4d24663fccee = t430;

    // 0xe19d4d24663fcd2a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t431;
    *(uint8_t*)0xe19d4d24663fccee = t431;

    // 0xe19d4d24663fcd2c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t432;
    *(uint8_t*)0xe19d4d24663fccee = t432;

    // 0xe19d4d24663fcd2e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t433;
    *(uint8_t*)0xe19d4d24663fccee = t433;

    // 0xe19d4d24663fcd30: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t434;
    *(uint8_t*)0xe19d4d24663fccee = t434;

    // 0xe19d4d24663fcd32: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t435;
    *(uint8_t*)0xe19d4d24663fccee = t435;

    // 0xe19d4d24663fcd34: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t436;
    *(uint8_t*)0xe19d4d24663fccee = t436;

    // 0xe19d4d24663fcd36: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t437;
    *(uint8_t*)0xe19d4d24663fccee = t437;

    // 0xe19d4d24663fcd38: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t438;
    *(uint8_t*)0xe19d4d24663fccee = t438;

    // 0xe19d4d24663fcd3a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t439;
    *(uint8_t*)0xe19d4d24663fccee = t439;

    // 0xe19d4d24663fcd3c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t440;
    *(uint8_t*)0xe19d4d24663fccee = t440;

    // 0xe19d4d24663fcd3e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t441;
    *(uint8_t*)0xe19d4d24663fccee = t441;

    // 0xe19d4d24663fcd40: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t442;
    *(uint8_t*)0xe19d4d24663fccee = t442;

    // 0xe19d4d24663fcd42: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t443;
    *(uint8_t*)0xe19d4d24663fccee = t443;
```
