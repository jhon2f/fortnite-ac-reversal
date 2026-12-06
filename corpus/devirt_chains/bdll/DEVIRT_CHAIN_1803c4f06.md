# Devirtualized pseudocode — chain bdll_1803c4f06

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c4f06` |
| seed | `0x6cfd63139ef5819f` |
| insns_emulated | `3808` |
| expected_insns | `1112` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfebfde31737ecc7a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1107 |
| raw mem_writes | 6377 |
| stmts after lifting | 2400 |
| constant-only writes before fold | 1227 |
| constant-only writes after fold  | 1227 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 631 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.59 |

## Final register state (meta.final_regs)

```
   rax = 0xc95caafe40ff0a90
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xfebfde31737ecc7c
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2852)
    t2 = zext<?>(v2855)
    t3 = zext<?>(v2863)
    t4 = zext<?>(v2866)
    t5 = (v2874 >> 0x1e)
    t6 = zext<?>(v2896)
    t7 = zext<?>(v2899)
    t8 = zext<?>(v2915)
    t9 = zext<?>(v2926)
   t10 = (v2916 << 0x1e)
   t11 = (v2867 | v2934)
   t12 = (v2948 >> 0x3c)
   t13 = concat(extract<63:8>(v2950), (extract<7:0>(v2950) + zext<?>(v2959)))
   t14 = zext<?>(v2974)
   t15 = (v2975 << 0x3c)
   t16 = (v2941 & v2984)
   t17 = (v2986 + v3003)
   t18 = (v3011 + v2977)
   t19 = (v3104 - v3027)
   t20 = (v3027 + v2993)
   t21 = (v4232 ^ v4228)
   t22 = (v4234 * v4228)
   t23 = (v4245 >> 0x3c)
   t24 = (v4271 >> 0x30)
   t25 = zext<?>(v4282)
   t26 = (v4275 >> (zext<64>(extract<7:0>(v4247)) & 0x3f))
   t27 = (v4304 ^ v4302)
   t28 = (v4308 * v4302)
   t29 = (v4319 >> 0x3c)
   t30 = (v4328 >> 0x30)
   t31 = zext<?>(v4339)
   t32 = (v4332 >> (zext<64>(extract<7:0>(v4321)) & 0x3f))
   t33 = (v4285 ^ v4241)
   t34 = (v4349 * v4228)
   t35 = (v4342 ^ v4315)
   t36 = (v4360 * v4302)
   t37 = (v4373 ^ v4371)
   t38 = (v4375 * v4371)
   t39 = (v4386 >> 0x3c)
   t40 = (v4395 >> 0x30)
   t41 = zext<?>(v4406)
   t42 = (v4399 >> (zext<64>(extract<7:0>(v4388)) & 0x3f))
   t43 = (v4409 ^ v4382)
   t44 = (v4416 * v4371)
   t45 = (v4423 ^ v4356)
   t46 = (v4434 ^ v4427)
   t47 = (v4445 ^ v4443)
   t48 = (v4447 * v4443)
   t49 = (v4458 >> 0x3c)
   t50 = (v4467 >> 0x30)
   t51 = zext<?>(v4478)
   t52 = (v4471 >> (zext<64>(extract<7:0>(v4460)) & 0x3f))
   t53 = (v4481 ^ v4454)
   t54 = (v4488 * v4443)
   t55 = (v4495 ^ v4356)
   t56 = (v4506 ^ v4499)
   t57 = (v4367 ^ v4356)
   t58 = (v4580 + v4562)
   t59 = (v4508 | v4436)
   t60 = concat(0x0, ((v4602 == 1) ? 0x1 : 0x0))
   t61 = (v4306 ^ v4606)
   t62 = (v4608 * v4606)
   t63 = (v4619 >> 0x3c)
   t64 = (v4628 >> 0x30)
   t65 = zext<?>(v4639)
   t66 = (v4632 >> (zext<64>(extract<7:0>(v4621)) & 0x3f))
   t67 = (v4642 ^ v4615)
   t68 = (v4649 * v4606)
   t69 = (v4656 ^ v4356)
   t70 = concat(0x0, ((v4682 == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v4751)
   t72 = (v4582 * v4752)
   t73 = (v4938 - v4923)
   t74 = (v4961 + v4923)
   t75 = (v5137 - v5144)
   t76 = (v5160 + v5152)
   t77 = (v5174 ^ v5170)
   t78 = (v5176 * v5170)
   t79 = (v5187 >> 0x3c)
   t80 = (v5196 >> 0x20)
   t81 = zext<?>(v5207)
   t82 = (v5200 >> (zext<64>(extract<7:0>(v5189)) & 0x3f))
   t83 = (v5210 ^ v5183)
   t84 = (v5226 ^ v5224)
   t85 = (v5228 * v5224)
   t86 = (v5239 >> 0x3c)
   t87 = (v5248 >> 0x20)
   t88 = zext<?>(v5259)
   t89 = (v5252 >> (zext<64>(extract<7:0>(v5241)) & 0x3f))
   t90 = (v5217 * v5170)
   t91 = (v5262 ^ v5235)
   t92 = (v5273 * v5224)
   t93 = (v5280 ^ v5269)
   t94 = (v5293 ^ v5291)
   t95 = (v5295 * v5291)
   t96 = (v5306 >> 0x3c)
   t97 = (v5315 >> 0x20)
   t98 = zext<?>(v5326)
   t99 = (v5319 >> (zext<64>(extract<7:0>(v5308)) & 0x3f))
  t100 = (v5336 ^ v5284)
  t101 = (v5329 ^ v5302)
  t102 = (v5345 * v5291)
  t103 = (v5352 ^ v5269)
  t104 = (v5363 ^ v5356)
  t105 = (v5365 | v5338)
  t106 = concat(extract<63:8>(v5302), ((v5381 == 1) ? 0x1 : 0x0))
  t107 = (v5387 ^ v5385)
  t108 = (v5389 * v5385)
  t109 = (v5400 >> 0x3c)
  t110 = (v5409 >> 0x20)
  t111 = zext<?>(v5424)
  t112 = (v5417 >> (zext<64>(extract<7:0>(v5402)) & 0x3f))
  t113 = concat(extract<63:8>(v5302), (((v5381 == 1) ? 0x1 : 0x0) & v2847))
  t114 = (v5427 ^ v5396)
  t115 = (v5441 * v5385)
  t116 = (v5448 ^ v5269)
  t117 = concat(0x0, ((v5474 == 1) ? 0x1 : 0x0))
  t118 = (v5482 ^ v5480)
  t119 = (v5484 * v5480)
  t120 = (v5495 >> 0x3c)
  t121 = (v5504 >> 0x20)
  t122 = zext<?>(v5515)
  t123 = (v5508 >> (zext<64>(extract<7:0>(v5497)) & 0x3f))
  t124 = zext<?>(v5526)
  t125 = zext<?>(v5529)
  t126 = (v5518 ^ v5491)
  t127 = (v5548 * v5480)
  t128 = (v5555 ^ v5269)
  t129 = (v5372 + v5144)
  t130 = (v5585 - v5577)
  t131 = (v5595 + v5587)
  t132 = (v5597 * v5530)
  t133 = (v5605 + v5577)
  t134 = (v5619 ^ v5617)
  t135 = (v5621 * v5617)
  t136 = (v5632 >> 0x3c)
  t137 = concat(extract<63:8>(v5559), 0x3a)
  t138 = zext<?>(v5645)
  t139 = (v5641 >> 0x3a)
  t140 = zext<?>(v5655)
  t141 = (v5648 >> (zext<64>(extract<7:0>(v5634)) & 0x3f))
  t142 = (v5658 ^ v5628)
  t143 = (v5665 * v5617)
  t144 = (v5678 ^ v5676)
  t145 = (v5682 * v5676)
  t146 = (v5693 >> 0x3c)
  t147 = zext<?>(v5704)
  t148 = (v5702 >> 0x3a)
  t149 = zext<?>(v5714)
  t150 = (v5707 >> (zext<64>(extract<7:0>(v5695)) & 0x3f))
  t151 = (v5717 ^ v5689)
  t152 = (v5724 * v5676)
  t153 = (v5746 - v5609)
  t154 = (v5672 ^ v5731)
  t155 = concat(extract<63:8>(v5172), ((v5788 == 1) ? 0x1 : 0x0))
  t156 = (v5815 ^ v5813)
  t157 = (v5819 * v5813)
  t158 = (v5830 >> 0x3c)
  t159 = zext<?>(v5841)
  t160 = (v5839 >> 0x3a)
  t161 = zext<?>(v5851)
  t162 = (v5844 >> (zext<64>(extract<7:0>(v5832)) & 0x3f))
  t163 = (v5854 ^ v5826)
  t164 = (v5869 * v5813)
  t165 = (v5876 ^ v5731)
  t166 = concat(0x0, ((v5902 == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v5906)
  t168 = (v5817 ^ v5916)
  t169 = (v5920 * v5916)
  t170 = (v5931 >> 0x3c)
  t171 = zext<?>(v5942)
  t172 = (v5940 >> 0x3a)
  t173 = zext<?>(v5952)
  t174 = (v5945 >> (zext<64>(extract<7:0>(v5933)) & 0x3f))
  t175 = (v5955 ^ v5927)
  t176 = (v5962 * v5916)
  t177 = zext<?>(v5973)
  t178 = concat(extract<63:8>(v5974), (((v5788 == 1) ? 0x1 : 0x0) & ((v5902 == 1) ? 0x1 : 0x0)))
  t179 = concat(extract<63:8>(v5974), 0x0)
  t180 = (v5969 ^ v5731)
  t181 = concat(0x0, ((v6012 == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v6016)
  t183 = (v6028 ^ v6026)
  t184 = (v6030 * v6026)
  t185 = (v6041 >> 0x3c)
  t186 = zext<?>(v6054)
  t187 = (v6050 >> 0x3a)
  t188 = zext<?>(v6064)
  t189 = (v6057 >> (zext<64>(extract<7:0>(v6043)) & 0x3f))
  t190 = (v6067 ^ v6052)
  t191 = (v6074 * v6026)
  t192 = (v6081 ^ v5731)
  t193 = (v6105 - v6103)
  t194 = (v6115 + v6107)
  t195 = -(v6103)
  t196 = (v6167 + v6159)
  t197 = (v5609 + v3486)
  t198 = (v6201 + v6193)
  t199 = (v6267 - v6260)
  t200 = (v6277 + v6269)
  t201 = (v6351 + v6345)
  t202 = zext<?>(v6550)
  t203 = zext<?>(v6565)
  t204 = zext<?>(v6568)
  t205 = zext<?>(v6573)
  t206 = (v6582 >> 0x1d)
  t207 = zext<?>(v6600)
  t208 = (v6389 ^ v6548)
  t209 = (v6608 - v6615)
  t210 = (v6615 + v6625)
  t211 = zext<?>(v6637)
  t212 = zext<?>(v6642)
  t213 = zext<?>(v6650)
  t214 = zext<?>(v6658)
  t215 = (v6668 >> 0x1e)
  t216 = zext<?>(v6686)
  t217 = zext<?>(v6689)
  t218 = concat(0x0, (((~(v6706) & ~(v6710)) == 1) ? 0x1 : 0x0))
  t219 = concat(0x0, (((~(v6723) & ~(v6727)) == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v6731)
  t221 = zext<?>(v6742)
  t222 = zext<?>(v6750)
  t223 = zext<?>(v6759)
  t224 = zext<?>(v6768)
  t225 = (v6760 << 0x1e)
  t226 = (v6659 | v6776)
  t227 = (v6548 >> 0x3b)
  t228 = zext<?>(v6808)
  t229 = (v6790 >> 0x3c)
  t230 = concat(extract<63:8>(v6690), (((~(v6832) & ~(v6836)) == 1) ? 0x1 : 0x0))
  t231 = zext<?>(v6840)
  t232 = concat(0x0, ((v6854 == 1) ? 0x1 : 0x0))
  t233 = concat(0x0, ((((~(v6706) & ~(v6710)) == 1) ? 0x1 : 0x0) & ((v6854 == 1) ? 0x1 : 0x0)))
  t234 = concat(0x0, (((((~(v6706) & ~(v6710)) == 1) ? 0x1 : 0x0) & ((v6854 == 1) ? 0x1 : 0x0)) | (((~(v6832) & ~(v6836)) == 1) ? 0x1 : 0x0)))
  t235 = concat(extract<63:8>(v6743), (((~(v6874) & ~(v6878)) == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v6910)
  t237 = zext<?>(v6919)
  t238 = concat(extract<63:8>(v6920), ((v6933 == 1) ? 0x1 : 0x0))
  t239 = concat(0x0, ((((~(v6723) & ~(v6727)) == 1) ? 0x1 : 0x0) & ((v6933 == 1) ? 0x1 : 0x0)))
  t240 = concat(0x0, (((((~(v6723) & ~(v6727)) == 1) ? 0x1 : 0x0) & ((v6933 == 1) ? 0x1 : 0x0)) | (((~(v6874) & ~(v6878)) == 1) ? 0x1 : 0x0)))
  t241 = concat(0x0, ((((((~(v6723) & ~(v6727)) == 1) ? 0x1 : 0x0) & ((v6933 == 1) ? 0x1 : 0x0)) | (((~(v6874) & ~(v6878)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6808)))
  t242 = concat(0x0, (0xe + extract<7:0>(v6816)))
  t243 = concat(0x0, ((0xe + extract<7:0>(v6816)) + (((((~(v6706) & ~(v6710)) == 1) ? 0x1 : 0x0) & ((v6854 == 1) ? 0x1 : 0x0)) | (((~(v6832) & ~(v6836)) == 1) ? 0x1 : 0x0))))
  t244 = concat(0x0, (((0xe + extract<7:0>(v6816)) + (((((~(v6706) & ~(v6710)) == 1) ? 0x1 : 0x0) & ((v6854 == 1) ? 0x1 : 0x0)) | (((~(v6832) & ~(v6836)) == 1) ? 0x1 : 0x0))) - ((((((~(v6723) & ~(v6727)) == 1) ? 0x1 : 0x0) & ((v6933 == 1) ? 0x1 : 0x0)) | (((~(v6874) & ~(v6878)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6808))))
  t245 = (v6783 & v6983)
  t246 = zext<?>(v6993)
  t247 = (v6994 << 0x3c)
  t248 = (v6985 - v6629)
  t249 = (v7003 + v6996)
  t250 = (v7030 - v6629)
  t251 = (v7032 + v7023)
  t252 = (v6625 + v7050)
  t253 = -(v7054)
  t254 = (v7062 * v7070)
  t255 = (v7040 - v7050)
  t256 = (v7076 - v7072)
  t257 = (v7092 + v7084)
  t258 = (v7113 - v6629)
  t259 = (v7115 + v7104)
  t260 = (v7123 - v7050)
  t261 = (v7137 - v7072)
  t262 = (v7161 + v7153)
  t263 = (v7173 - v6629)
  t264 = (v7050 + v6629)
  t265 = (v7179 - v7050)
  t266 = (v7187 + v7072)
  t267 = (v7189 - v7072)
  t268 = (v7249 + v7241)
  t269 = (v7295 - v7297)
  t270 = (v7299 + v7288)
  t271 = (v7315 + v7307)
  t272 = (v7297 + v7336)
  t273 = (v7327 - v7340)
  t274 = (v7358 + v7348)
  t275 = (v7372 - v7356)
  t276 = (v7356 + v7368)
  t277 = (v7336 + v7368)
  t278 = (v7374 - v7368)
  t279 = -(v7384)
  t280 = (v7408 * v7070)
  t281 = (v7382 + v7410)
  t282 = (v7392 - v7410)
  t283 = (v7400 - v7410)
  t284 = (v7499 | v7506)
  t285 = (v7508 | v7070)
  t286 = (v7515 | v7048)
  t287 = (v7529 * v7489)
  t288 = zext<?>(v7589)
  t289 = concat(extract<63:8>(v7590), 0x0)
  t290 = zext<?>(v7608)
  t291 = (v7812 + v4562)
  t292 = (v7814 * v7506)
  t293 = (v7826 - v7822)
  t294 = (v7836 + v7828)
  t295 = (v7838 * v7070)
  t296 = (v7846 + v7822)
  t297 = (v7858 - v7850)
  t298 = (v7868 + v7860)
  t299 = (v7892 - v7884)
  t300 = (v7884 + v3486)
  t301 = (v7914 + v7906)
  t302 = (v7943 * v7506)
  t303 = (v7949 * v7506)
  t304 = (v7955 + v7951)
  t305 = (v7951 - v7965)
  t306 = (v7977 + v7969)
  t307 = (v7969 - v7987)
  t308 = (v7991 + v7999)
  t309 = (v8001 * v7070)
  t310 = (v7991 - v8003)
  t311 = (v8015 + v8007)
  t312 = (v7999 + v8029)
  t313 = (v8057 + v8049)
  t314 = (v7945 + v3525)
  t315 = (v8071 + v7965)
  t316 = (v8079 + v7987)
  t317 = (v8087 + v8003)
  t318 = (v8127 + v8119)
  t319 = (v8129 + v6237)
  t320 = (v8335 * v8333)
  t321 = (v8341 >> 0x20)
  t322 = (v8350 >> 0x3c)
  t323 = (v8343 >> (zext<64>(extract<7:0>(v8352)) & 0x3f))
  t324 = (v8359 ^ v8337)
  t325 = (v8366 * v8333)
  t326 = (v8373 ^ v8331)
  t327 = (v8384 * v8377)
  t328 = -(v8386)
  t329 = (v8402 * v8377)
  t330 = -(v8404)
  t331 = (v8420 * v8377)
  t332 = -(v8422)
  t333 = (v8438 * v8377)
  t334 = -(v8440)
  t335 = (v8456 * v8377)
  t336 = (v8462 ^ v8331)
  t337 = (v8464 ^ v8458)
  t338 = (v8478 * v8377)
  t339 = (v8484 - v8480)
  t340 = extract<63:56>(v2059)
  t341 = extract<55:48>(v2059)
  t342 = extract<47:40>(v2059)
  t343 = extract<39:32>(v2059)
  t344 = extract<31:24>(v2059)
  t345 = extract<23:16>(v2059)
  t346 = extract<15:8>(v2059)
  t347 = extract<63:56>(v2050)
  t348 = extract<55:48>(v2050)
  t349 = extract<47:40>(v2050)
  t350 = extract<39:32>(v2050)
  t351 = extract<31:24>(v2050)
  t352 = extract<23:16>(v2050)
  t353 = extract<15:8>(v2050)
  t354 = extract<63:56>(v2056)
  t355 = extract<55:48>(v2056)
  t356 = extract<47:40>(v2056)
  t357 = extract<39:32>(v2056)
  t358 = extract<31:24>(v2056)
  t359 = extract<23:16>(v2056)
  t360 = extract<15:8>(v2056)
  t361 = extract<63:56>(v2048)
  t362 = extract<55:48>(v2048)
  t363 = extract<47:40>(v2048)
  t364 = extract<39:32>(v2048)
  t365 = extract<31:24>(v2048)
  t366 = extract<23:16>(v2048)
  t367 = extract<15:8>(v2048)
  t368 = extract<63:56>(v2049)
  t369 = extract<55:48>(v2049)
  t370 = extract<47:40>(v2049)
  t371 = extract<39:32>(v2049)
  t372 = extract<31:24>(v2049)
  t373 = extract<23:16>(v2049)
  t374 = extract<15:8>(v2049)
  t375 = extract<63:56>(v2055)
  t376 = extract<55:48>(v2055)
  t377 = extract<47:40>(v2055)
  t378 = extract<39:32>(v2055)
  t379 = extract<31:24>(v2055)
  t380 = extract<23:16>(v2055)
  t381 = extract<15:8>(v2055)
  t382 = extract<63:56>(v2054)
  t383 = extract<55:48>(v2054)
  t384 = extract<47:40>(v2054)
  t385 = extract<39:32>(v2054)
  t386 = extract<31:24>(v2054)
  t387 = extract<23:16>(v2054)
  t388 = extract<15:8>(v2054)
  t389 = extract<63:56>(v2051)
  t390 = extract<55:48>(v2051)
  t391 = extract<47:40>(v2051)
  t392 = extract<39:32>(v2051)
  t393 = extract<31:24>(v2051)
  t394 = extract<23:16>(v2051)
  t395 = extract<15:8>(v2051)
  t396 = extract<63:56>(v2247)
  t397 = extract<55:48>(v2247)
  t398 = extract<47:40>(v2247)
  t399 = extract<39:32>(v2247)
  t400 = extract<31:24>(v2247)
  t401 = extract<23:16>(v2247)
  t402 = extract<15:8>(v2247)
  t403 = extract<63:56>(v2058)
  t404 = extract<55:48>(v2058)
  t405 = extract<47:40>(v2058)
  t406 = extract<39:32>(v2058)
  t407 = extract<31:24>(v2058)
  t408 = extract<23:16>(v2058)
  t409 = extract<15:8>(v2058)
  t410 = extract<63:56>(v2053)
  t411 = extract<55:48>(v2053)
  t412 = extract<47:40>(v2053)
  t413 = extract<39:32>(v2053)
  t414 = extract<31:24>(v2053)
  t415 = extract<23:16>(v2053)
  t416 = extract<15:8>(v2053)
  t417 = extract<63:56>(v2057)
  t418 = extract<55:48>(v2057)
  t419 = extract<47:40>(v2057)
  t420 = extract<39:32>(v2057)
  t421 = extract<31:24>(v2057)
  t422 = extract<23:16>(v2057)
  t423 = extract<15:8>(v2057)
  t424 = extract<31:0>(v2792)
  t425 = (v2852 & 0x3fffffff)
  t426 = extract<31:0>((0x8 + v2792))
  t427 = (v2863 & 0x3fffffff)
  t428 = extract<63:56>(v2792)
  t429 = extract<55:48>(v2792)
  t430 = extract<47:40>(v2792)
  t431 = extract<39:32>(v2792)
  t432 = extract<31:24>(v2792)
  t433 = extract<23:16>(v2792)
  t434 = extract<15:8>(v2792)
  t435 = extract<31:0>(v2889)
  t436 = (v2896 & 0x3fffffff)
  t437 = (v2866 - v2855)
  t438 = (extract<31:0>(v2889) + zext<?>(v2909))
  t439 = (v2915 & 0x3fffffff)
  t440 = (v2926 - v2899)
  t441 = (extract<7:0>(v2950) + zext<?>(v2959))
  t442 = zext<?>(v2973)
  t443 = extract<63:56>(v3499)
  t444 = extract<55:48>(v3499)
  t445 = extract<47:40>(v3499)
  t446 = extract<39:32>(v3499)
  t447 = extract<31:24>(v3499)
  t448 = extract<23:16>(v3499)
  t449 = extract<15:8>(v3499)
  t450 = extract<63:56>(v3512)
  t451 = extract<55:48>(v3512)
  t452 = extract<47:40>(v3512)
  t453 = extract<39:32>(v3512)
  t454 = extract<31:24>(v3512)
  t455 = extract<23:16>(v3512)
  t456 = extract<15:8>(v3512)
  t457 = extract<63:56>(v3538)
  t458 = extract<55:48>(v3538)
  t459 = extract<47:40>(v3538)
  t460 = extract<39:32>(v3538)
  t461 = extract<31:24>(v3538)
  t462 = extract<23:16>(v3538)
  t463 = extract<15:8>(v3538)
  t464 = extract<63:56>(v3551)
  t465 = extract<55:48>(v3551)
  t466 = extract<47:40>(v3551)
  t467 = extract<39:32>(v3551)
  t468 = extract<31:24>(v3551)
  t469 = extract<23:16>(v3551)
  t470 = extract<15:8>(v3551)
  t471 = extract<63:56>(v3564)
  t472 = extract<55:48>(v3564)
  t473 = extract<47:40>(v3564)
  t474 = extract<39:32>(v3564)
  t475 = extract<31:24>(v3564)
  t476 = extract<23:16>(v3564)
  t477 = extract<15:8>(v3564)
  t478 = extract<63:56>(v3577)
  t479 = extract<55:48>(v3577)
  t480 = extract<47:40>(v3577)
  t481 = extract<39:32>(v3577)
  t482 = extract<31:24>(v3577)
  t483 = extract<23:16>(v3577)
  t484 = extract<15:8>(v3577)
  t485 = extract<31:0>(v4247)
  t486 = extract<31:0>(v4321)
  t487 = extract<31:0>(v4388)
  t488 = extract<31:0>(v4460)
  t489 = extract<63:56>(v4562)
  t490 = extract<55:48>(v4562)
  t491 = extract<47:40>(v4562)
  t492 = extract<39:32>(v4562)
  t493 = extract<31:24>(v4562)
  t494 = extract<23:16>(v4562)
  t495 = extract<15:8>(v4562)
  t496 = extract<31:0>(v4621)
  t497 = (v4660 - v4667)
  t498 = (extract<31:0>(v4684) & extract<31:0>(v4604))
  t499 = extract<63:56>(v4752)
  t500 = extract<55:48>(v4752)
  t501 = extract<47:40>(v4752)
  t502 = extract<39:32>(v4752)
  t503 = extract<31:24>(v4751)
  t504 = extract<23:16>(v4751)
  t505 = extract<15:8>(v4751)
  t506 = extract<31:0>(v5189)
  t507 = extract<31:0>(v5241)
  t508 = extract<31:0>(v5308)
  t509 = extract<31:0>(v5402)
  t510 = (v5452 - v5459)
  t511 = extract<31:0>(v5497)
  t512 = (((v5381 == 1) ? 0x1 : 0x0) & v2847)
  t513 = zext<?>(v5525)
  t514 = (extract<31:0>(v5478) & v5526)
  t515 = extract<63:56>(v5530)
  t516 = extract<55:48>(v5530)
  t517 = extract<47:40>(v5530)
  t518 = extract<39:32>(v5530)
  t519 = extract<31:24>(v5529)
  t520 = extract<23:16>(v5529)
  t521 = extract<15:8>(v5529)
  t522 = extract<63:56>(v5559)
  t523 = extract<55:48>(v5559)
  t524 = extract<47:40>(v5559)
  t525 = extract<39:32>(v5559)
  t526 = extract<31:24>(v5559)
  t527 = extract<23:16>(v5559)
  t528 = extract<15:8>(v5559)
  t529 = extract<31:0>(v5643)
  t530 = extract<31:0>(v5634)
  t531 = extract<31:0>(v5695)
  t532 = (v5773 - v5780)
  t533 = extract<31:0>(v5832)
  t534 = (v5880 - v5887)
  t535 = extract<31:0>(v5904)
  t536 = extract<31:0>(v5933)
  t537 = extract<31:0>(v5807)
  t538 = (v5990 - v5997)
  t539 = extract<31:0>(v6014)
  t540 = extract<31:0>(v6043)
  t541 = extract<63:56>(v6085)
  t542 = extract<55:48>(v6085)
  t543 = extract<47:40>(v6085)
  t544 = extract<39:32>(v6085)
  t545 = extract<31:24>(v6085)
  t546 = extract<23:16>(v6085)
  t547 = extract<15:8>(v6085)
  t548 = extract<63:56>(v6237)
  t549 = extract<55:48>(v6237)
  t550 = extract<47:40>(v6237)
  t551 = extract<39:32>(v6237)
  t552 = extract<31:24>(v6237)
  t553 = extract<23:16>(v6237)
  t554 = extract<15:8>(v6237)
  t555 = extract<63:56>(v6359)
  t556 = extract<55:48>(v6359)
  t557 = extract<47:40>(v6359)
  t558 = extract<39:32>(v6359)
  t559 = extract<31:24>(v6359)
  t560 = extract<23:16>(v6359)
  t561 = extract<15:8>(v6359)
  t562 = (0x363790bd & extract<31:0>(v6548))
  t563 = extract<31:0>((v6551 * 0x2))
  t564 = extract<31:0>((v6538 + v6548))
  t565 = (v6568 - v6565)
  t566 = (extract<31:0>(v6584) & 0x57285d91)
  t567 = extract<31:0>(v6548)
  t568 = (v6637 & 0x3fffffff)
  t569 = (v6568 & 0x3fffffff)
  t570 = (v6573 & 0x3fffffff)
  t571 = extract<31:0>((v6679 + v6670))
  t572 = (extract<31:0>(v6670) & 0x3fffffff)
  t573 = (v6642 - v6650)
  t574 = (v6658 - v6650)
  t575 = (v6686 + extract<31:0>(v6712))
  t576 = (v6731 & 0x3fffffff)
  t577 = (v6731 - v6600)
  t578 = (v6750 - extract<31:0>(v6729))
  t579 = (0x3fffffff & v6759)
  t580 = (extract<31:0>(v6792) & 0x1d)
  t581 = (v6689 - v6742)
  t582 = (0xab942ec8 + extract<31:0>(v6712))
  t583 = (v6840 & 0x3fffffff)
  t584 = (v6768 - v6742)
  t585 = extract<63:56>(v6882)
  t586 = extract<55:48>(v6882)
  t587 = extract<47:40>(v6882)
  t588 = extract<39:32>(v6882)
  t589 = extract<31:24>(v6882)
  t590 = extract<23:16>(v6882)
  t591 = extract<15:8>(v6882)
  t592 = extract<63:56>(v6895)
  t593 = extract<55:48>(v6895)
  t594 = extract<47:40>(v6895)
  t595 = extract<39:32>(v6895)
  t596 = extract<31:24>(v6895)
  t597 = extract<23:16>(v6895)
  t598 = extract<15:8>(v6895)
  t599 = (v6600 + extract<31:0>(v6729))
  t600 = -(v6910)
  t601 = (v6919 & 0x3fffffff)
  t602 = (((0xe + extract<7:0>(v6816)) + (((((~(v6706) & ~(v6710)) == 1) ? 0x1 : 0x0) & ((v6854 == 1) ? 0x1 : 0x0)) | (((~(v6832) & ~(v6836)) == 1) ? 0x1 : 0x0))) - ((((((~(v6723) & ~(v6727)) == 1) ? 0x1 : 0x0) & ((v6933 == 1) ? 0x1 : 0x0)) | (((~(v6874) & ~(v6878)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6808)))
  t603 = zext<?>(v6992)
  t604 = extract<63:56>(v7265)
  t605 = extract<55:48>(v7265)
  t606 = extract<47:40>(v7265)
  t607 = extract<39:32>(v7265)
  t608 = extract<31:24>(v7265)
  t609 = extract<23:16>(v7265)
  t610 = extract<15:8>(v7265)
  t611 = extract<63:56>(v7464)
  t612 = extract<55:48>(v7464)
  t613 = extract<47:40>(v7464)
  t614 = extract<39:32>(v7464)
  t615 = extract<31:24>(v7464)
  t616 = extract<23:16>(v7464)
  t617 = extract<15:8>(v7464)
  t618 = extract<63:56>(v7540)
  t619 = extract<55:48>(v7540)
  t620 = extract<47:40>(v7540)
  t621 = extract<39:32>(v7540)
  t622 = extract<31:24>(v7540)
  t623 = extract<23:16>(v7540)
  t624 = extract<15:8>(v7540)
  t625 = extract<63:56>(v7924)
  t626 = extract<55:48>(v7924)
  t627 = extract<47:40>(v7924)
  t628 = extract<39:32>(v7924)
  t629 = extract<31:24>(v7924)
  t630 = extract<23:16>(v7924)
  t631 = extract<15:8>(v7924)
  t632 = extract<63:56>(v8193)
  t633 = extract<55:48>(v8193)
  t634 = extract<47:40>(v8193)
  t635 = extract<39:32>(v8193)
  t636 = extract<31:24>(v8193)
  t637 = extract<23:16>(v8193)
  t638 = extract<15:8>(v8193)
  t639 = extract<63:56>(v8197)
  t640 = extract<55:48>(v8197)
  t641 = extract<47:40>(v8197)
  t642 = extract<39:32>(v8197)
  t643 = extract<31:24>(v8197)
  t644 = extract<23:16>(v8197)
  t645 = extract<15:8>(v8197)
  t646 = extract<63:56>(v8213)
  t647 = extract<55:48>(v8213)
  t648 = extract<47:40>(v8213)
  t649 = extract<39:32>(v8213)
  t650 = extract<31:24>(v8213)
  t651 = extract<23:16>(v8213)
  t652 = extract<15:8>(v8213)
  t653 = extract<63:56>(v8171)
  t654 = extract<55:48>(v8171)
  t655 = extract<47:40>(v8171)
  t656 = extract<39:32>(v8171)
  t657 = extract<31:24>(v8171)
  t658 = extract<23:16>(v8171)
  t659 = extract<15:8>(v8171)
  t660 = extract<63:56>(v8205)
  t661 = extract<55:48>(v8205)
  t662 = extract<47:40>(v8205)
  t663 = extract<39:32>(v8205)
  t664 = extract<31:24>(v8205)
  t665 = extract<23:16>(v8205)
  t666 = extract<15:8>(v8205)
  t667 = extract<7:0>(v8480)
  t668 = (0x2 * extract<7:0>(v8480))
  t669 = (0x3 * extract<7:0>(v8480))
  t670 = (0x4 * extract<7:0>(v8480))
  t671 = (0x5 * extract<7:0>(v8480))
  t672 = (0x6 * extract<7:0>(v8480))
  t673 = (0x7 * extract<7:0>(v8480))
  t674 = (0x8 * extract<7:0>(v8480))
  t675 = (0x9 * extract<7:0>(v8480))
  t676 = (0xa * extract<7:0>(v8480))
  t677 = (0xb * extract<7:0>(v8480))
  t678 = (0xc * extract<7:0>(v8480))
  t679 = (0xd * extract<7:0>(v8480))
  t680 = (0xe * extract<7:0>(v8480))
  t681 = (0xf * extract<7:0>(v8480))
  t682 = (0x10 * extract<7:0>(v8480))
  t683 = (0x11 * extract<7:0>(v8480))
  t684 = (0x12 * extract<7:0>(v8480))
  t685 = (0x13 * extract<7:0>(v8480))
  t686 = (0x14 * extract<7:0>(v8480))
  t687 = (0x15 * extract<7:0>(v8480))
  t688 = (0x16 * extract<7:0>(v8480))
  t689 = (0x17 * extract<7:0>(v8480))
  t690 = (0x18 * extract<7:0>(v8480))
  t691 = (0x19 * extract<7:0>(v8480))
  t692 = (0x1a * extract<7:0>(v8480))
  t693 = (0x1b * extract<7:0>(v8480))
  t694 = (0x1c * extract<7:0>(v8480))
  t695 = (0x1d * extract<7:0>(v8480))
  t696 = (0x1e * extract<7:0>(v8480))
  t697 = (0x1f * extract<7:0>(v8480))
  t698 = (0x20 * extract<7:0>(v8480))
  t699 = (0x21 * extract<7:0>(v8480))
  t700 = (0x22 * extract<7:0>(v8480))
  t701 = (0x23 * extract<7:0>(v8480))
  t702 = (0x24 * extract<7:0>(v8480))
  t703 = (0x25 * extract<7:0>(v8480))
  t704 = (0x26 * extract<7:0>(v8480))
  t705 = (0x27 * extract<7:0>(v8480))
  t706 = (0x28 * extract<7:0>(v8480))
  t707 = (0x29 * extract<7:0>(v8480))
  t708 = (0x2a * extract<7:0>(v8480))
  t709 = (0x2b * extract<7:0>(v8480))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18139138c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1806de23a: mov rbp, rsp
    rbp = v2770;

    // 0x1806de244: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x1806de24c: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x1806de25b: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1806de282: mov rdi, rdx
    rdi = v2835;

    // 0x1806de28e: mov ecx, esi
    rcx = t1;

    // 0x1806de290: and ecx, ebx
    rcx = t2;

    // 0x1806de292: lea r8d, [rsi + 8]
    r8 = t3;

    // 0x1806de296: and r8d, ebx
    r8 = t4;

    // 0x1806de299: mov rdx, rsi
    rdx = v2792;

    // 0x1806de29c: mov r11, rsi
    r11 = v2792;

    // 0x1806de2a3: shr rdx, 0x1e
    rdx = t5;

    // 0x1806de2a7: mov esi, edx
    rsi = t6;

    // 0x1806de2a9: and esi, ebx
    rsi = t7;

    // 0x1806de2ae: adc edx, 0
    rdx = t8;

    // 0x1806de2b1: mov ecx, edx
    rcx = t8;

    // 0x1806de2b3: and ecx, ebx
    rcx = t9;

    // 0x1806de2b5: shl rdx, 0x1e
    rdx = t10;

    // 0x1806de2b9: or r8, rdx
    r8 = t11;

    // 0x1806de2bc: mov rdx, r11
    rdx = v2876;

    // 0x1806de2bf: shr rdx, 0x3c
    rdx = t12;

    // 0x1806de2c5: adc dl, 0
    rdx = t13;

    // 0x1806de2c8: movzx edx, dl
    rdx = t14;

    // 0x1806de2cb: shl rdx, 0x3c
    rdx = t15;

    // 0x1806de2d9: and r8, rcx
    r8 = t16;

    // 0x1806de2ec: add r8, rcx
    r8 = t17;

    // 0x1806de2ef: add r8, rdx
    r8 = t18;

    // 0x1806de2f2: imul r8, rdi
    r8 = v3019;

    // 0x1806de332: sub rcx, r8
    rcx = t19;

    // 0x1806de335: add r8, rax
    r8 = t20;

    // 0x1806de344: add r8, rcx
    r8 = v3120;

    // 0x1806de351: mov r10, rax
    r10 = v3128;

    // 0x1806de35b: mov rdx, r10
    rdx = v3153;

    // 0x1806de36d: mov r9, r10
    r9 = v3153;

    // 0x1806de38b: mov r10, rax
    r10 = v3128;

    // 0x1806de395: mov rdx, r10
    rdx = v3225;

    // 0x1806de39c: mov r11, r10
    r11 = v3225;

    // 0x1806de3a9: xor r11, r10
    r11 = v3225;

    // 0x1806de3ca: mov r10, rax
    r10 = v3128;

    // 0x1806de3d4: mov rdx, r10
    rdx = v3296;

    // 0x1806de3db: mov r11, r10
    r11 = v3296;

    // 0x1806de3e8: xor r11, r10
    r11 = v3296;

    // 0x1806de3ff: mov r14, rax
    r14 = v3128;

    // 0x1806de409: mov r11, rax
    r11 = v3128;

    // 0x1806de416: mov r10, rsi
    r10 = v3379;

    // 0x1806de43e: mov rdx, r14
    rdx = v3425;

    // 0x1806de445: mov r15, r14
    r15 = v3425;

    // 0x1806de452: xor r15, r14
    r15 = v3425;

    // 0x1806de469: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1806de474: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1806de47d: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1806de486: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1806de48f: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1806de49b: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1806de4aa: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1806de4b9: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x1806de4e6: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1806de53d: add r10, r11
    r10 = v3371;

    // 0x1806de54a: mov r14, qword ptr [rbp - 0x20]
    r14 = v2807;

    // 0x1806de551: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v2794;

    // 0x1806de57f: mov r12, r9
    r12 = v3737;

    // 0x1806de582: xor r12, r15
    r12 = v3739;

    // 0x1806de589: mov rdx, r12
    rdx = v3761;

    // 0x1806de590: mov r11, r12
    r11 = v3761;

    // 0x1806de5aa: xor r11, r12
    r11 = v3761;

    // 0x1806de5bb: mov r15, r9
    r15 = v3737;

    // 0x1806de5be: xor r15, rbx
    r15 = v3815;

    // 0x1806de5c5: mov rdx, r15
    rdx = v3826;

    // 0x1806de5cc: mov r12, r15
    r12 = v3826;

    // 0x1806de5d9: xor r12, r15
    r12 = v3826;

    // 0x1806de5fa: mov r12, r9
    r12 = v3737;

    // 0x1806de5fd: xor r12, r15
    r12 = v3886;

    // 0x1806de604: mov rdx, r12
    rdx = v3897;

    // 0x1806de60b: mov r13, r12
    r13 = v3897;

    // 0x1806de61c: xor r13, r12
    r13 = v3897;

    // 0x1806de633: mov r15, rsi
    r15 = v3379;

    // 0x1806de64e: xor r9, rbx
    r9 = v3994;

    // 0x1806de655: mov rdx, r9
    rdx = v4003;

    // 0x1806de65c: mov r12, r9
    r12 = v4003;

    // 0x1806de669: xor r12, r9
    r12 = v4003;

    // 0x1806de69a: mov r8, r14
    r8 = v3704;

    // 0x1806de6b4: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3525;

    // 0x1806de6fd: add r10, r15
    r10 = v3963;

    // 0x1806de704: add rsi, r15
    rsi = v3963;

    // 0x1806de707: mov r14, rsi
    r14 = v4212;

    // 0x1806de70e: mov rdi, rcx
    rdi = v4222;

    // 0x1806de71b: mov rax, qword ptr [rbp - 0x18]
    rax = v2792;

    // 0x1806de71f: mov r12, rax
    r12 = v4230;

    // 0x1806de722: xor r12, r9
    r12 = t21;

    // 0x1806de725: imul r12, r9
    r12 = t22;

    // 0x1806de729: mov rsi, r12
    rsi = v4241;

    // 0x1806de72c: shr rsi, 0x3c
    rsi = t23;

    // 0x1806de739: mov r11, r12
    r11 = v4241;

    // 0x1806de73e: shr r11, cl
    r11 = t24;

    // 0x1806de741: mov ecx, esi
    rcx = t25;

    // 0x1806de743: shr r11, cl
    r11 = t26;

    // 0x1806de746: add rdi, r15
    rdi = v3963;

    // 0x1806de749: mov rbx, rdi
    rbx = v4292;

    // 0x1806de756: mov r13, rax
    r13 = v4230;

    // 0x1806de759: mov rdi, rax
    rdi = v4230;

    // 0x1806de75c: xor r13, r15
    r13 = t27;

    // 0x1806de75f: imul r13, r15
    r13 = t28;

    // 0x1806de763: mov rsi, r13
    rsi = v4315;

    // 0x1806de766: shr rsi, 0x3c
    rsi = t29;

    // 0x1806de76a: mov r8, r13
    r8 = v4315;

    // 0x1806de76f: shr r8, cl
    r8 = t30;

    // 0x1806de772: mov ecx, esi
    rcx = t31;

    // 0x1806de774: shr r8, cl
    r8 = t32;

    // 0x1806de777: xor r11, r12
    r11 = t33;

    // 0x1806de77a: imul r11, r9
    r11 = t34;

    // 0x1806de77e: xor r8, r13
    r8 = t35;

    // 0x1806de781: imul r8, r15
    r8 = t36;

    // 0x1806de78f: mov r15, rax
    r15 = v4230;

    // 0x1806de792: xor r15, r9
    r15 = t37;

    // 0x1806de795: imul r15, r9
    r15 = t38;

    // 0x1806de799: mov rsi, r15
    rsi = v4382;

    // 0x1806de79c: shr rsi, 0x3c
    rsi = t39;

    // 0x1806de7a0: mov r12, r15
    r12 = v4382;

    // 0x1806de7a5: shr r12, cl
    r12 = t40;

    // 0x1806de7a8: mov ecx, esi
    rcx = t41;

    // 0x1806de7aa: shr r12, cl
    r12 = t42;

    // 0x1806de7ad: xor r12, r15
    r12 = t43;

    // 0x1806de7b0: imul r12, r9
    r12 = t44;

    // 0x1806de7b4: xor r12, r11
    r12 = t45;

    // 0x1806de7c1: xor r15, r12
    r15 = t46;

    // 0x1806de7ce: mov r12, rax
    r12 = v4230;

    // 0x1806de7d1: xor r12, r9
    r12 = t47;

    // 0x1806de7d4: imul r12, r9
    r12 = t48;

    // 0x1806de7d8: mov rsi, r12
    rsi = v4454;

    // 0x1806de7db: shr rsi, 0x3c
    rsi = t49;

    // 0x1806de7df: mov r13, r12
    r13 = v4454;

    // 0x1806de7e4: shr r13, cl
    r13 = t50;

    // 0x1806de7e7: mov ecx, esi
    rcx = t51;

    // 0x1806de7e9: shr r13, cl
    r13 = t52;

    // 0x1806de7ec: xor r13, r12
    r13 = t53;

    // 0x1806de7ef: imul r13, r9
    r13 = t54;

    // 0x1806de7f3: xor r13, r11
    r13 = t55;

    // 0x1806de800: xor rcx, r13
    rcx = t56;

    // 0x1806de803: mov rax, qword ptr [rbp - 0x30]
    rax = v3089;

    // 0x1806de81f: xor r8, r11
    r8 = t57;

    // 0x1806de833: add r13, r8
    r13 = t58;

    // 0x1806de839: or rcx, r15
    rcx = t59;

    // 0x1806de83c: sete r9b
    r9 = t60;

    // 0x1806de84a: xor rdi, r15
    rdi = t61;

    // 0x1806de84d: imul rdi, r15
    rdi = t62;

    // 0x1806de851: mov rsi, rdi
    rsi = v4615;

    // 0x1806de854: shr rsi, 0x3c
    rsi = t63;

    // 0x1806de858: mov r12, rdi
    r12 = v4615;

    // 0x1806de85d: shr r12, cl
    r12 = t64;

    // 0x1806de860: mov ecx, esi
    rcx = t65;

    // 0x1806de862: shr r12, cl
    r12 = t66;

    // 0x1806de865: xor r12, rdi
    r12 = t67;

    // 0x1806de868: imul r12, r15
    r12 = t68;

    // 0x1806de86c: xor r12, r11
    r12 = t69;

    // 0x1806de87e: sete al
    rax = t70;

    // 0x1806de88b: mov r10, qword ptr [rbp - 0x68]
    r10 = v3657;

    // 0x1806de88f: mov r15, r10
    r15 = v4688;

    // 0x1806de892: xor r15, r11
    r15 = v4686;

    // 0x1806de899: mov rsi, r15
    rsi = v4699;

    // 0x1806de8a0: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2807;

    // 0x1806de8af: mov rdi, r15
    rdi = v4699;

    // 0x1806de8bd: and eax, r9d
    rax = t71;

    // 0x1806de8d8: mov r11, r10
    r11 = v4688;

    // 0x1806de8db: xor r11, r9
    r11 = v4781;

    // 0x1806de8e2: mov rsi, r11
    rsi = v4792;

    // 0x1806de8e9: mov r15, r11
    r15 = v4792;

    // 0x1806de918: mov r15, r10
    r15 = v4688;

    // 0x1806de91b: xor r15, r11
    r15 = v4852;

    // 0x1806de922: mov rsi, r15
    rsi = v4863;

    // 0x1806de929: mov r12, r15
    r12 = v4863;

    // 0x1806de94e: imul r13, rax
    r13 = t72;

    // 0x1806de952: mov r8, qword ptr [rbp - 0x10]
    r8 = v2835;

    // 0x1806de966: sub r15, r13
    r15 = t73;

    // 0x1806de971: imul r15, rax
    r15 = v4940;

    // 0x1806de975: or rcx, r9
    rcx = v4845;

    // 0x1806de986: mov rsi, r10
    rsi = v4688;

    // 0x1806de989: xor rsi, r11
    rsi = v4974;

    // 0x1806de990: mov rax, rsi
    rax = v4985;

    // 0x1806de997: mov r12, rsi
    r12 = v4985;

    // 0x1806de9c4: mov r8, rcx
    r8 = v5060;

    // 0x1806de9d1: xor r10, rax
    r10 = v5064;

    // 0x1806de9d8: mov rsi, r10
    rsi = v5073;

    // 0x1806de9df: mov r12, r10
    r12 = v5073;

    // 0x1806dea05: add r15, r13
    r15 = t74;

    // 0x1806dea08: sub r12, r15
    r12 = t75;

    // 0x1806dea15: add rdi, r12
    rdi = t76;

    // 0x1806dea22: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3499;

    // 0x1806dea26: mov rax, rdx
    rax = v5172;

    // 0x1806dea29: xor rax, r9
    rax = t77;

    // 0x1806dea2c: imul rax, r9
    rax = t78;

    // 0x1806dea30: mov rsi, rax
    rsi = v5183;

    // 0x1806dea33: shr rsi, 0x3c
    rsi = t79;

    // 0x1806dea37: mov r11, rax
    r11 = v5183;

    // 0x1806dea3d: shr r11, cl
    r11 = t80;

    // 0x1806dea40: mov ecx, esi
    rcx = t81;

    // 0x1806dea42: shr r11, cl
    r11 = t82;

    // 0x1806dea45: xor r11, rax
    r11 = t83;

    // 0x1806dea52: mov r13, rdx
    r13 = v5172;

    // 0x1806dea55: xor r13, rax
    r13 = t84;

    // 0x1806dea58: imul r13, rax
    r13 = t85;

    // 0x1806dea5c: mov rsi, r13
    rsi = v5235;

    // 0x1806dea5f: shr rsi, 0x3c
    rsi = t86;

    // 0x1806dea63: mov r12, r13
    r12 = v5235;

    // 0x1806dea69: shr r12, cl
    r12 = t87;

    // 0x1806dea6c: mov ecx, esi
    rcx = t88;

    // 0x1806dea6e: shr r12, cl
    r12 = t89;

    // 0x1806dea71: imul r11, r9
    r11 = t90;

    // 0x1806dea75: xor r12, r13
    r12 = t91;

    // 0x1806dea78: imul r12, rax
    r12 = t92;

    // 0x1806dea7c: xor r12, r11
    r12 = t93;

    // 0x1806dea89: mov r9, rdx
    r9 = v5172;

    // 0x1806dea8c: xor r9, rax
    r9 = t94;

    // 0x1806dea8f: imul r9, rax
    r9 = t95;

    // 0x1806dea93: mov rsi, r9
    rsi = v5302;

    // 0x1806dea96: shr rsi, 0x3c
    rsi = t96;

    // 0x1806dea9a: mov r13, r9
    r13 = v5302;

    // 0x1806deaa0: shr r13, cl
    r13 = t97;

    // 0x1806deaa3: mov ecx, esi
    rcx = t98;

    // 0x1806deaa5: shr r13, cl
    r13 = t99;

    // 0x1806deab2: xor rcx, r12
    rcx = t100;

    // 0x1806deab5: xor r13, r9
    r13 = t101;

    // 0x1806deab8: imul r13, rax
    r13 = t102;

    // 0x1806deabc: xor r13, r11
    r13 = t103;

    // 0x1806deac9: xor rax, r13
    rax = t104;

    // 0x1806deacc: imul rdi, r8
    rdi = v5162;

    // 0x1806dead0: or rax, rcx
    rax = t105;

    // 0x1806dead3: sete r9b
    r9 = t106;

    // 0x1806deae1: mov r12, rdx
    r12 = v5172;

    // 0x1806deae4: xor r12, rax
    r12 = t107;

    // 0x1806deae7: imul r12, rax
    r12 = t108;

    // 0x1806deaeb: mov rsi, r12
    rsi = v5396;

    // 0x1806deaee: shr rsi, 0x3c
    rsi = t109;

    // 0x1806deaf2: mov r13, r12
    r13 = v5396;

    // 0x1806deafc: shr r13, cl
    r13 = t110;

    // 0x1806deaff: mov ecx, esi
    rcx = t111;

    // 0x1806deb01: shr r13, cl
    r13 = t112;

    // 0x1806deb04: and r9b, byte ptr [rbp - 0x10]
    r9 = t113;

    // 0x1806deb08: xor r13, r12
    r13 = t114;

    // 0x1806deb0b: imul r13, rax
    r13 = t115;

    // 0x1806deb0f: xor r13, r11
    r13 = t116;

    // 0x1806deb21: sete cl
    rcx = t117;

    // 0x1806deb24: mov r8, rcx
    r8 = v5476;

    // 0x1806deb31: mov r12, rdx
    r12 = v5172;

    // 0x1806deb34: xor r12, rax
    r12 = t118;

    // 0x1806deb37: imul r12, rax
    r12 = t119;

    // 0x1806deb3b: mov rsi, r12
    rsi = v5491;

    // 0x1806deb3e: shr rsi, 0x3c
    rsi = t120;

    // 0x1806deb42: mov r13, r12
    r13 = v5491;

    // 0x1806deb48: shr r13, cl
    r13 = t121;

    // 0x1806deb4b: mov ecx, esi
    rcx = t122;

    // 0x1806deb4d: shr r13, cl
    r13 = t123;

    // 0x1806deb50: movzx ecx, r9b
    rcx = t124;

    // 0x1806deb54: and r8d, ecx
    r8 = t125;

    // 0x1806deb5e: xor r13, r12
    r13 = t126;

    // 0x1806deb61: imul r13, rax
    r13 = t127;

    // 0x1806deb65: xor r13, r11
    r13 = t128;

    // 0x1806deb6f: add rdi, r15
    rdi = t129;

    // 0x1806deb72: mov rax, r13
    rax = v5559;

    // 0x1806deb75: sub rax, rdi
    rax = t130;

    // 0x1806deb82: add r11, rax
    r11 = t131;

    // 0x1806deb85: imul r11, r8
    r11 = t132;

    // 0x1806deb89: add r11, rdi
    r11 = t133;

    // 0x1806deb96: mov rdi, rdx
    rdi = v5172;

    // 0x1806deb99: xor rdi, rax
    rdi = t134;

    // 0x1806deb9c: imul rdi, rax
    rdi = t135;

    // 0x1806deba0: mov rsi, rdi
    rsi = v5628;

    // 0x1806deba3: shr rsi, 0x3c
    rsi = t136;

    // 0x1806deba7: mov r15, rdi
    r15 = v5628;

    // 0x1806debaa: mov r13b, byte ptr [rbp - 0x28]
    r13 = t137;

    // 0x1806debae: mov ecx, r13d
    rcx = t138;

    // 0x1806debb1: shr r15, cl
    r15 = t139;

    // 0x1806debb4: mov ecx, esi
    rcx = t140;

    // 0x1806debb6: shr r15, cl
    r15 = t141;

    // 0x1806debb9: xor r15, rdi
    r15 = t142;

    // 0x1806debbc: imul r15, rax
    r15 = t143;

    // 0x1806debca: mov rdi, rdx
    rdi = v5172;

    // 0x1806debcd: mov r14, rdx
    r14 = v5172;

    // 0x1806debd0: xor rdi, rax
    rdi = t144;

    // 0x1806debd3: imul rdi, rax
    rdi = t145;

    // 0x1806debd7: mov rsi, rdi
    rsi = v5689;

    // 0x1806debda: shr rsi, 0x3c
    rsi = t146;

    // 0x1806debde: mov r9, rdi
    r9 = v5689;

    // 0x1806debe1: mov ecx, r13d
    rcx = t147;

    // 0x1806debe4: shr r9, cl
    r9 = t148;

    // 0x1806debe7: mov ecx, esi
    rcx = t149;

    // 0x1806debe9: shr r9, cl
    r9 = t150;

    // 0x1806debec: xor r9, rdi
    r9 = t151;

    // 0x1806debef: imul r9, rax
    r9 = t152;

    // 0x1806debf3: mov r12, qword ptr [rbp - 0x30]
    r12 = v3089;

    // 0x1806dec07: sub rdi, r11
    rdi = t153;

    // 0x1806dec18: xor r15, r9
    r15 = t154;

    // 0x1806dec28: mov rax, qword ptr [rbp - 0xa0]
    rax = v4102;

    // 0x1806dec36: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4517;

    // 0x1806dec3e: sete dl
    rdx = t155;

    // 0x1806dec4e: mov r10, r14
    r10 = v5680;

    // 0x1806dec51: mov r8, r14
    r8 = v5680;

    // 0x1806dec54: xor r10, rax
    r10 = t156;

    // 0x1806dec57: imul r10, rax
    r10 = t157;

    // 0x1806dec5b: mov rsi, r10
    rsi = v5826;

    // 0x1806dec5e: shr rsi, 0x3c
    rsi = t158;

    // 0x1806dec62: mov r15, r10
    r15 = v5826;

    // 0x1806dec65: mov ecx, r13d
    rcx = t159;

    // 0x1806dec68: shr r15, cl
    r15 = t160;

    // 0x1806dec6b: mov ecx, esi
    rcx = t161;

    // 0x1806dec6d: shr r15, cl
    r15 = t162;

    // 0x1806dec70: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4532;

    // 0x1806dec79: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4547;

    // 0x1806dec82: xor r15, r10
    r15 = t163;

    // 0x1806dec85: imul r15, rax
    r15 = t164;

    // 0x1806dec89: xor r15, r9
    r15 = t165;

    // 0x1806dec9b: sete cl
    rcx = t166;

    // 0x1806dec9e: mov r14d, ecx
    r14 = t167;

    // 0x1806decae: mov r15, r8
    r15 = v5817;

    // 0x1806decb1: xor r8, rax
    r8 = t168;

    // 0x1806decb4: imul r8, rax
    r8 = t169;

    // 0x1806decb8: mov rsi, r8
    rsi = v5927;

    // 0x1806decbb: shr rsi, 0x3c
    rsi = t170;

    // 0x1806decbf: mov r10, r8
    r10 = v5927;

    // 0x1806decc2: mov ecx, r13d
    rcx = t171;

    // 0x1806decc5: shr r10, cl
    r10 = t172;

    // 0x1806decc8: mov ecx, esi
    rcx = t173;

    // 0x1806decca: shr r10, cl
    r10 = t174;

    // 0x1806deccd: xor r10, r8
    r10 = t175;

    // 0x1806decd0: imul r10, rax
    r10 = t176;

    // 0x1806decd4: mov ebx, edx
    rbx = t177;

    // 0x1806decd6: and bl, r14b
    rbx = t178;

    // 0x1806decd9: and bl, r12b
    rbx = t179;

    // 0x1806decdc: xor r10, r9
    r10 = t180;

    // 0x1806decee: sete cl
    rcx = t181;

    // 0x1806decf1: mov r10d, ecx
    r10 = t182;

    // 0x1806ded01: mov rcx, r15
    rcx = v5918;

    // 0x1806ded04: xor rcx, rax
    rcx = t183;

    // 0x1806ded07: imul rcx, rax
    rcx = t184;

    // 0x1806ded0b: mov rsi, rcx
    rsi = v6037;

    // 0x1806ded0e: shr rsi, 0x3c
    rsi = t185;

    // 0x1806ded12: mov r8, rcx
    r8 = v6037;

    // 0x1806ded15: mov rdx, rcx
    rdx = v6037;

    // 0x1806ded18: mov ecx, r13d
    rcx = t186;

    // 0x1806ded1b: shr r8, cl
    r8 = t187;

    // 0x1806ded1e: mov ecx, esi
    rcx = t188;

    // 0x1806ded20: shr r8, cl
    r8 = t189;

    // 0x1806ded23: xor r8, rdx
    r8 = t190;

    // 0x1806ded26: imul r8, rax
    r8 = t191;

    // 0x1806ded2a: xor r8, r9
    r8 = t192;

    // 0x1806ded31: lea rax, [r11 + rdi]
    rax = v5609;

    // 0x1806ded35: mov rcx, r8
    rcx = v6085;

    // 0x1806ded38: sub rcx, rax
    rcx = t193;

    // 0x1806ded45: add rsi, rcx
    rsi = t194;

    // 0x1806ded52: mov r9, rcx
    r9 = v6127;

    // 0x1806ded59: neg rax
    rax = t195;

    // 0x1806ded5c: sub rax, rsi
    rax = v6151;

    // 0x1806ded69: add rcx, rax
    rcx = t196;

    // 0x1806ded6c: add r11, qword ptr [rbp - 0xb0]
    r11 = t197;

    // 0x1806ded73: add r11, rdi
    r11 = v6177;

    // 0x1806ded76: add r11, rsi
    r11 = v6185;

    // 0x1806ded83: add rdx, r11
    rdx = t198;

    // 0x1806ded86: mov rax, qword ptr [rbp - 0x70]
    rax = v4082;

    // 0x1806ded91: mov r10, rax
    r10 = v6213;

    // 0x1806ded98: add rdx, rcx
    rdx = v6203;

    // 0x1806deda9: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2807;

    // 0x1806dedb0: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3512;

    // 0x1806dedb4: sub rdi, rax
    rdi = t199;

    // 0x1806dedc1: add rcx, rdi
    rcx = t200;

    // 0x1806dedc6: mov r11, rsi
    r11 = v6258;

    // 0x1806dedd4: mov r8, qword ptr [rbp - 0x60]
    r8 = v3048;

    // 0x1806dedd8: or r8, rsi
    r8 = v6309;

    // 0x1806deddb: mov rdx, r10
    rdx = v6224;

    // 0x1806dedde: or rdx, r9
    rdx = v6138;

    // 0x1806dede5: or r8, rdx
    r8 = v6311;

    // 0x1806dede8: imul r8, rcx
    r8 = v6279;

    // 0x1806dedf9: add rcx, r8
    rcx = t201;

    // 0x1806dee27: mov r10, qword ptr [rbp - 0x68]
    r10 = v3657;

    // 0x1806dee2b: mov r9, r10
    r9 = v6399;

    // 0x1806dee2e: xor r9, rsi
    r9 = v6397;

    // 0x1806dee35: mov rax, r9
    rax = v6410;

    // 0x1806dee3c: mov r8, r9
    r8 = v6410;

    // 0x1806dee59: xor r10, r9
    r10 = v6452;

    // 0x1806dee60: mov rax, r10
    rax = v6461;

    // 0x1806dee67: mov r11, r10
    r11 = v6461;

    // 0x1806dee71: shr r11, cl
    r11 = v6478;

    // 0x1806deea3: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3577;

    // 0x1806deeaa: and eax, r11d
    rax = t202;

    // 0x1806deeb0: lea edx, [rdi + rax*2]
    rdx = t203;

    // 0x1806deeb3: lea eax, [r8 + r11]
    rax = t204;

    // 0x1806deeb7: mov ecx, eax
    rcx = t204;

    // 0x1806deeb9: sub eax, edx
    rax = t205;

    // 0x1806deebb: mov rdx, r11
    rdx = v6548;

    // 0x1806deebe: shr rdx, 0x1d
    rdx = t206;

    // 0x1806deec2: mov rsi, r8
    rsi = v6538;

    // 0x1806deec9: and edx, esi
    rdx = t207;

    // 0x1806deecb: xor r12, r11
    r12 = t208;

    // 0x1806deece: mov r13, qword ptr [rbp - 0xe8]
    r13 = v3538;

    // 0x1806deed5: sub r12, r13
    r12 = t209;

    // 0x1806deed8: imul r12, qword ptr [rbp - 0x18]
    r12 = v6617;

    // 0x1806deedd: add r13, r12
    r13 = t210;

    // 0x1806deee0: mov ebx, r11d
    rbx = t211;

    // 0x1806deee8: and ebx, esi
    rbx = t212;

    // 0x1806deeea: and ecx, esi
    rcx = t213;

    // 0x1806deeec: and eax, esi
    rax = t214;

    // 0x1806deef4: mov rsi, r11
    rsi = v6548;

    // 0x1806deef7: shr rsi, 0x1e
    rsi = t215;

    // 0x1806deefb: mov r10, r8
    r10 = v6538;

    // 0x1806def02: lea r14d, [r10 + rsi]
    r14 = t216;

    // 0x1806def06: and esi, r15d
    rsi = t217;

    // 0x1806def0d: seta dil
    rdi = t218;

    // 0x1806def16: seta r9b
    r9 = t219;

    // 0x1806def1a: add r14d, edi
    r14 = t220;

    // 0x1806def1d: mov ebx, r14d
    rbx = t220;

    // 0x1806def20: and ebx, r15d
    rbx = t221;

    // 0x1806def23: sub r14d, edx
    r14 = t222;

    // 0x1806def26: sub r14d, r9d
    r14 = t223;

    // 0x1806def29: and r15d, r14d
    r15 = t224;

    // 0x1806def2c: shl r14, 0x1e
    r14 = t225;

    // 0x1806def30: or rax, r14
    rax = t226;

    // 0x1806def33: mov r14, r11
    r14 = v6548;

    // 0x1806def36: shr r11, 0x3b
    r11 = t227;

    // 0x1806def3a: mov rcx, r8
    rcx = v6538;

    // 0x1806def41: and r11d, r8d
    r11 = t228;

    // 0x1806def44: shr r14, 0x3c
    r14 = t229;

    // 0x1806def4e: seta sil
    rsi = t230;

    // 0x1806def52: add r10d, edi
    r10 = t231;

    // 0x1806def5c: sete r8b
    r8 = t232;

    // 0x1806def60: and dil, r8b
    rdi = t233;

    // 0x1806def63: or dil, sil
    rdi = t234;

    // 0x1806def69: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2673;

    // 0x1806def70: mov r8, qword ptr [rbp - 0x10]
    r8 = v6237;

    // 0x1806def77: mov r8, qword ptr [rbp - 0xb8]
    r8 = v6359;

    // 0x1806def82: seta bl
    rbx = t235;

    // 0x1806def85: add edx, r9d
    rdx = t236;

    // 0x1806def88: neg edx
    rdx = t237;

    // 0x1806def90: sete dl
    rdx = t238;

    // 0x1806def93: and r9b, dl
    r9 = t239;

    // 0x1806def96: or r9b, bl
    r9 = t240;

    // 0x1806def99: add r9b, r11b
    r9 = t241;

    // 0x1806def9c: add cl, r14b
    rcx = t242;

    // 0x1806def9f: add cl, dil
    rcx = t243;

    // 0x1806defa2: sub cl, r9b
    rcx = t244;

    // 0x1806defaf: and rax, rdx
    rax = t245;

    // 0x1806defb2: movzx ecx, cl
    rcx = t246;

    // 0x1806defb5: shl rcx, 0x3c
    rcx = t247;

    // 0x1806defb9: sub rax, r13
    rax = t248;

    // 0x1806defbc: add rax, rcx
    rax = t249;

    // 0x1806defc9: mov r8, qword ptr [rbp - 0x20]
    r8 = v2807;

    // 0x1806defd0: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2794;

    // 0x1806defd7: sub rdx, r13
    rdx = t250;

    // 0x1806defda: add rdx, rcx
    rdx = t251;

    // 0x1806defdd: mov r14, qword ptr [rbp - 0xc8]
    r14 = v5108;

    // 0x1806defe4: imul rax, r14
    rax = v7011;

    // 0x1806defe8: add r12, rax
    r12 = t252;

    // 0x1806defeb: neg r12
    r12 = t253;

    // 0x1806defee: mov r15, qword ptr [rbp - 0xc0]
    r15 = v5530;

    // 0x1806deff5: imul r12, r15
    r12 = t254;

    // 0x1806deff9: sub rdx, rax
    rdx = t255;

    // 0x1806deffc: sub rdx, r12
    rdx = t256;

    // 0x1806df009: add rcx, rdx
    rcx = t257;

    // 0x1806df019: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3525;

    // 0x1806df01d: mov rsi, rbx
    rsi = v7111;

    // 0x1806df020: sub rsi, r13
    rsi = t258;

    // 0x1806df023: add rsi, rdx
    rsi = t259;

    // 0x1806df026: mov r9, qword ptr [rbp - 0x90]
    r9 = v5756;

    // 0x1806df031: sub rsi, rax
    rsi = t260;

    // 0x1806df034: sub rsi, r12
    rsi = t261;

    // 0x1806df037: sub rsi, rcx
    rsi = v7145;

    // 0x1806df044: add rdx, rsi
    rdx = t262;

    // 0x1806df055: mov r10, rbx
    r10 = v7111;

    // 0x1806df058: sub rsi, r13
    rsi = t263;

    // 0x1806df05b: lea rdi, [rax + r13]
    rdi = t264;

    // 0x1806df05f: sub rsi, rax
    rsi = t265;

    // 0x1806df062: add rdi, r12
    rdi = t266;

    // 0x1806df065: sub rsi, r12
    rsi = t267;

    // 0x1806df068: add rdi, rcx
    rdi = v7197;

    // 0x1806df06b: sub rsi, rcx
    rsi = v7205;

    // 0x1806df073: add rdi, rdx
    rdi = v7213;

    // 0x1806df076: sub rsi, rdx
    rsi = v7221;

    // 0x1806df083: add rax, rsi
    rax = t268;

    // 0x1806df086: mov rbx, qword ptr [rbp - 0x70]
    rbx = v6213;

    // 0x1806df08e: add rax, rdi
    rax = v7233;

    // 0x1806df091: mov r11, qword ptr [rbp - 0x98]
    r11 = v2673;

    // 0x1806df0a9: mov rcx, r10
    rcx = v7177;

    // 0x1806df0ac: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3551;

    // 0x1806df0b3: sub rcx, rdx
    rcx = t269;

    // 0x1806df0b6: add rcx, rax
    rcx = t270;

    // 0x1806df0c3: add rax, rcx
    rax = t271;

    // 0x1806df0d4: mov r8, qword ptr [rbp - 0x18]
    r8 = v4948;

    // 0x1806df0d8: imul rax, r8
    rax = v7317;

    // 0x1806df0dc: add rdx, rax
    rdx = t272;

    // 0x1806df0df: sub rcx, rdx
    rcx = t273;

    // 0x1806df0e2: mov rdi, rdx
    rdi = v7340;

    // 0x1806df0ef: add rdx, rcx
    rdx = t274;

    // 0x1806df0f2: imul rdx, r14
    rdx = v7360;

    // 0x1806df0f6: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3128;

    // 0x1806df0fd: sub rsi, rdi
    rsi = t275;

    // 0x1806df100: lea rcx, [rdi + rdx]
    rcx = t276;

    // 0x1806df104: add rax, rdx
    rax = t277;

    // 0x1806df107: sub rsi, rdx
    rsi = t278;

    // 0x1806df10a: neg rax
    rax = t279;

    // 0x1806df10d: mov rdx, rax
    rdx = v7400;

    // 0x1806df110: imul rdx, r15
    rdx = t280;

    // 0x1806df114: add rcx, rdx
    rcx = t281;

    // 0x1806df117: sub rsi, rdx
    rsi = t282;

    // 0x1806df11a: sub rax, rdx
    rax = t283;

    // 0x1806df121: add rcx, rsi
    rcx = v7414;

    // 0x1806df124: sub rax, rsi
    rax = v7430;

    // 0x1806df127: mov r10, qword ptr [rbp - 0x60]
    r10 = v6320;

    // 0x1806df12f: add rax, rcx
    rax = v7442;

    // 0x1806df132: mov rsi, r11
    rsi = v7273;

    // 0x1806df13c: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3564;

    // 0x1806df143: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3657;

    // 0x1806df147: sub rcx, rdx
    rcx = v7485;

    // 0x1806df14a: mov rax, r8
    rax = v7334;

    // 0x1806df14d: or rax, r9
    rax = v7497;

    // 0x1806df150: mov r11, qword ptr [rbp - 0xd8]
    r11 = v4752;

    // 0x1806df157: or rax, r11
    rax = t284;

    // 0x1806df15a: or rax, r15
    rax = t285;

    // 0x1806df15d: or rax, r14
    rax = t286;

    // 0x1806df160: or rax, r10
    rax = v7522;

    // 0x1806df163: imul rax, rcx
    rax = t287;

    // 0x1806df167: add rax, rdx
    rax = v7536;

    // 0x1806df171: mov r12, rsi
    r12 = v7472;

    // 0x1806df17e: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3603;

    // 0x1806df185: sub rax, rdi
    rax = v7563;

    // 0x1806df18d: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3590;

    // 0x1806df194: sbb rcx, rsi
    rcx = v7575;

    // 0x1806df197: mov r9, qword ptr [rbp - 0x30]
    r9 = v3089;

    // 0x1806df19b: mov edx, dword ptr [rbp - 0x38]
    rdx = t288;

    // 0x1806df19e: and dl, r9b
    rdx = t289;

    // 0x1806df1a1: and dl, byte ptr [rbp - 0x40]
    rdx = t289;

    // 0x1806df1a7: mov r13d, dword ptr [rbp - 0x48]
    r13 = t290;

    // 0x1806df1d6: add rax, rdi
    rax = v7565;

    // 0x1806df1ec: mov rax, qword ptr [rbp - 0x120]
    rax = v3616;

    // 0x1806df1f3: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4102;

    // 0x1806df1fa: sub rcx, rax
    rcx = v7707;

    // 0x1806df201: add rcx, rax
    rcx = v7705;

    // 0x1806df216: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3642;

    // 0x1806df21d: sub rax, rdi
    rax = v7742;

    // 0x1806df225: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3629;

    // 0x1806df22c: sbb rcx, rsi
    rcx = v7754;

    // 0x1806df237: add rax, rdi
    rax = v7744;

    // 0x1806df257: add rax, qword ptr [rbp - 0xf0]
    rax = t291;

    // 0x1806df25e: imul rax, r11
    rax = t292;

    // 0x1806df262: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5559;

    // 0x1806df269: sub rdx, rax
    rdx = t293;

    // 0x1806df276: add rcx, rdx
    rcx = t294;

    // 0x1806df279: imul rcx, r15
    rcx = t295;

    // 0x1806df27d: add rcx, rax
    rcx = t296;

    // 0x1806df280: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6085;

    // 0x1806df284: sub rdx, rcx
    rdx = t297;

    // 0x1806df291: add rax, rdx
    rax = t298;

    // 0x1806df294: mov r13, qword ptr [rbp - 0x28]
    r13 = v6127;

    // 0x1806df29c: add rax, rcx
    rax = v7850;

    // 0x1806df2a9: sub rcx, rax
    rcx = t299;

    // 0x1806df2b0: add rax, qword ptr [rbp - 0xb0]
    rax = t300;

    // 0x1806df2c1: add rdx, rax
    rdx = t301;

    // 0x1806df2c4: add rdx, rcx
    rdx = v7916;

    // 0x1806df2d9: imul rax, r11
    rax = t302;

    // 0x1806df2e7: imul rdx, r11
    rdx = t303;

    // 0x1806df2f5: add rcx, rdx
    rcx = t304;

    // 0x1806df2f8: imul rcx, qword ptr [rbp - 0x18]
    rcx = v7957;

    // 0x1806df2fd: sub rdx, rcx
    rdx = t305;

    // 0x1806df30a: add rsi, rdx
    rsi = t306;

    // 0x1806df30d: imul rsi, r14
    rsi = v7979;

    // 0x1806df311: sub rdx, rsi
    rdx = t307;

    // 0x1806df31e: lea r8, [rdx + rdi]
    r8 = t308;

    // 0x1806df322: imul r8, r15
    r8 = t309;

    // 0x1806df326: sub rdx, r8
    rdx = t310;

    // 0x1806df333: add r9, rdx
    r9 = t311;

    // 0x1806df33e: sub rdx, r9
    rdx = v8007;

    // 0x1806df341: add rdi, rdx
    rdi = t312;

    // 0x1806df348: sub rdx, rdi
    rdx = v8029;

    // 0x1806df355: add r10, rdx
    r10 = t313;

    // 0x1806df35c: add rax, qword ptr [rbp - 0x78]
    rax = t314;

    // 0x1806df360: add rax, rcx
    rax = t315;

    // 0x1806df363: add rax, rsi
    rax = t316;

    // 0x1806df366: add rax, r8
    rax = t317;

    // 0x1806df369: add rax, r9
    rax = v8095;

    // 0x1806df36c: add rax, rdi
    rax = v8103;

    // 0x1806df36f: add rax, r10
    rax = v8111;

    // 0x1806df37c: add rcx, rax
    rcx = t318;

    // 0x1806df37f: add rcx, qword ptr [rbp - 0x10]
    rcx = t319;

    // 0x1806df38a: pop rbp
    rbp = v2057;

    // 0x1803c33b6: mov rsp, r12
    rsp = v7559;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6895;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7265;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7464;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7540;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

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
    rax = v7721;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v8187;

    // 0x180185aa0: mov rbx, rcx
    rbx = v8185;

    // 0x180185aad: mov rdx, rcx
    rdx = v8185;

    // 0x180185ab0: imul rdx, rax
    rdx = t320;

    // 0x180185ab4: mov r15, rdx
    r15 = v8337;

    // 0x180185ab7: shr r15, 0x20
    r15 = t321;

    // 0x180185abb: mov rcx, rdx
    rcx = v8337;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t322;

    // 0x180185ac2: shr r15, cl
    r15 = t323;

    // 0x180185ac5: xor r15, rdx
    r15 = t324;

    // 0x180185ac8: imul r15, rax
    r15 = t325;

    // 0x180185acc: xor r15, rbx
    r15 = t326;

    // 0x180185ad9: imul rax, r15
    rax = t327;

    // 0x180185ae4: neg rax
    rax = t328;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t329;

    // 0x180185b00: neg rax
    rax = t330;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t331;

    // 0x180185b1c: neg rax
    rax = t332;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t333;

    // 0x180185b38: neg rax
    rax = t334;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t335;

    // 0x180185b57: xor r8, rbx
    r8 = t336;

    // 0x180185b5a: xor r8, rax
    r8 = t337;

    // 0x180185b67: imul rax, r15
    rax = t338;

    // 0x180185b72: sub r9, rax
    r9 = t339;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t340;
    *(uint8_t*)0x7fff001fee4e = t341;
    *(uint8_t*)0x7fff001fee4d = t342;
    *(uint8_t*)0x7fff001fee4c = t343;
    *(uint8_t*)0x7fff001fee4b = t344;
    *(uint8_t*)0x7fff001fee4a = t345;
    *(uint8_t*)0x7fff001fee49 = t346;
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
    *(uint8_t*)0x7fff001fee7f = t347;
    *(uint8_t*)0x7fff001fee7e = t348;
    *(uint8_t*)0x7fff001fee7d = t349;
    *(uint8_t*)0x7fff001fee7c = t350;
    *(uint8_t*)0x7fff001fee7b = t351;
    *(uint8_t*)0x7fff001fee7a = t352;
    *(uint8_t*)0x7fff001fee79 = t353;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t354;
    *(uint8_t*)0x7fff001fee26 = t355;
    *(uint8_t*)0x7fff001fee25 = t356;
    *(uint8_t*)0x7fff001fee24 = t357;
    *(uint8_t*)0x7fff001fee23 = t358;
    *(uint8_t*)0x7fff001fee22 = t359;
    *(uint8_t*)0x7fff001fee21 = t360;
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
    *(uint8_t*)0x7fff001feebf = t361;
    *(uint8_t*)0x7fff001feebe = t362;
    *(uint8_t*)0x7fff001feebd = t363;
    *(uint8_t*)0x7fff001feebc = t364;
    *(uint8_t*)0x7fff001feebb = t365;
    *(uint8_t*)0x7fff001feeba = t366;
    *(uint8_t*)0x7fff001feeb9 = t367;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t368;
    *(uint8_t*)0x7fff001feec6 = t369;
    *(uint8_t*)0x7fff001feec5 = t370;
    *(uint8_t*)0x7fff001feec4 = t371;
    *(uint8_t*)0x7fff001feec3 = t372;
    *(uint8_t*)0x7fff001feec2 = t373;
    *(uint8_t*)0x7fff001feec1 = t374;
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
    *(uint8_t*)0x7fff001feee7 = t375;
    *(uint8_t*)0x7fff001feee6 = t376;
    *(uint8_t*)0x7fff001feee5 = t377;
    *(uint8_t*)0x7fff001feee4 = t378;
    *(uint8_t*)0x7fff001feee3 = t379;
    *(uint8_t*)0x7fff001feee2 = t380;
    *(uint8_t*)0x7fff001feee1 = t381;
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
    *(uint8_t*)0x7fff001feeff = t382;
    *(uint8_t*)0x7fff001feefe = t383;
    *(uint8_t*)0x7fff001feefd = t384;
    *(uint8_t*)0x7fff001feefc = t385;
    *(uint8_t*)0x7fff001feefb = t386;
    *(uint8_t*)0x7fff001feefa = t387;
    *(uint8_t*)0x7fff001feef9 = t388;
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
    *(uint8_t*)0x7fff001fef0f = t389;
    *(uint8_t*)0x7fff001fef0e = t390;
    *(uint8_t*)0x7fff001fef0d = t391;
    *(uint8_t*)0x7fff001fef0c = t392;
    *(uint8_t*)0x7fff001fef0b = t393;
    *(uint8_t*)0x7fff001fef0a = t394;
    *(uint8_t*)0x7fff001fef09 = t395;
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
    *(uint8_t*)0x7fff001fef37 = t396;
    *(uint8_t*)0x7fff001fef36 = t397;
    *(uint8_t*)0x7fff001fef35 = t398;
    *(uint8_t*)0x7fff001fef34 = t399;
    *(uint8_t*)0x7fff001fef33 = t400;
    *(uint8_t*)0x7fff001fef32 = t401;
    *(uint8_t*)0x7fff001fef31 = t402;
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
    *(uint8_t*)0x7fff001fef67 = t403;
    *(uint8_t*)0x7fff001fef66 = t404;
    *(uint8_t*)0x7fff001fef65 = t405;
    *(uint8_t*)0x7fff001fef64 = t406;
    *(uint8_t*)0x7fff001fef63 = t407;
    *(uint8_t*)0x7fff001fef62 = t408;
    *(uint8_t*)0x7fff001fef61 = t409;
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
    *(uint8_t*)0x7fff001fef7f = t410;
    *(uint8_t*)0x7fff001fef7e = t411;
    *(uint8_t*)0x7fff001fef7d = t412;
    *(uint8_t*)0x7fff001fef7c = t413;
    *(uint8_t*)0x7fff001fef7b = t414;
    *(uint8_t*)0x7fff001fef7a = t415;
    *(uint8_t*)0x7fff001fef79 = t416;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t417;
    *(uint8_t*)0x7fff001fefbe = t418;
    *(uint8_t*)0x7fff001fefbd = t419;
    *(uint8_t*)0x7fff001fefbc = t420;
    *(uint8_t*)0x7fff001fefbb = t421;
    *(uint8_t*)0x7fff001fefba = t422;
    *(uint8_t*)0x7fff001fefb9 = t423;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c4f1d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18139139d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1813913ae: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1806de239: push rbp
    *(uint8_t*)0x7fff001fee37 = t417;
    *(uint8_t*)0x7fff001fee36 = t418;
    *(uint8_t*)0x7fff001fee35 = t419;
    *(uint8_t*)0x7fff001fee34 = t420;
    *(uint8_t*)0x7fff001fee33 = t421;
    *(uint8_t*)0x7fff001fee32 = t422;
    *(uint8_t*)0x7fff001fee31 = t423;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1806de254: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2794;

    // 0x1806de27c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x222c2947d9b21a52;

    // 0x1806de285: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2835;

    // 0x1806de28e: mov ecx, esi
    *(bytes<0>*)<sym> = t424;

    // 0x1806de290: and ecx, ebx
    *(bytes<0>*)<sym> = t425;

    // 0x1806de292: lea r8d, [rsi + 8]
    *(bytes<0>*)<sym> = t426;

    // 0x1806de296: and r8d, ebx
    *(bytes<0>*)<sym> = t427;

    // 0x1806de29f: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t428;
    *(uint8_t*)0x7fff001fee1e = t429;
    *(uint8_t*)0x7fff001fee1d = t430;
    *(uint8_t*)0x7fff001fee1c = t431;
    *(uint8_t*)0x7fff001fee1b = t432;
    *(uint8_t*)0x7fff001fee1a = t433;
    *(uint8_t*)0x7fff001fee19 = t434;
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x1806de2a7: mov esi, edx
    *(bytes<0>*)<sym> = t435;

    // 0x1806de2a9: and esi, ebx
    *(bytes<0>*)<sym> = t436;

    // 0x1806de2ab: cmp r8d, ecx
    *(bytes<0>*)<sym> = t437;

    // 0x1806de2ae: adc edx, 0
    *(bytes<0>*)<sym> = t438;

    // 0x1806de2b3: and ecx, ebx
    *(bytes<0>*)<sym> = t439;

    // 0x1806de2c3: cmp ecx, esi
    *(bytes<0>*)<sym> = t440;

    // 0x1806de2c8: movzx edx, dl
    *(bytes<0>*)<sym> = t441;
    *(bytes<0>*)<sym> = t442;

    // 0x1806de302: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xfe1933ba39b9b027;

    // 0x1806de309: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3048;

    // 0x1806de319: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xfe1933ba39b9b028;

    // 0x1806de31c: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x7a;
    *(uint8_t*)0x7fff001fee16 = 0x64;
    *(uint8_t*)0x7fff001fee15 = 0xd1;
    *(uint8_t*)0x7fff001fee14 = 0x14;
    *(uint8_t*)0x7fff001fee13 = 0x12;
    *(uint8_t*)0x7fff001fee12 = 0x7;
    *(uint8_t*)0x7fff001fee11 = 0xc7;
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x1806de324: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3089;

    // 0x1806de402: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v3128;

    // 0x1806de427: mov dword ptr [rbp - 0x88], edx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1806de466: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf039f9c83256833a;

    // 0x1806de46d: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xa4;
    *(uint8_t*)0x7fff001fed86 = 0xed;
    *(uint8_t*)0x7fff001fed85 = 0xac;
    *(uint8_t*)0x7fff001fed84 = 0x56;
    *(uint8_t*)0x7fff001fed83 = 0xfd;
    *(uint8_t*)0x7fff001fed82 = 0xad;
    *(uint8_t*)0x7fff001fed81 = 0xca;
    *(uint64_t*)0x7fff001fed80 = v3486;

    // 0x1806de479: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t443;
    *(uint8_t*)0x7fff001fede6 = t444;
    *(uint8_t*)0x7fff001fede5 = t445;
    *(uint8_t*)0x7fff001fede4 = t446;
    *(uint8_t*)0x7fff001fede3 = t447;
    *(uint8_t*)0x7fff001fede2 = t448;
    *(uint8_t*)0x7fff001fede1 = t449;
    *(uint64_t*)0x7fff001fede0 = v3499;

    // 0x1806de482: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t450;
    *(uint8_t*)0x7fff001fedde = t451;
    *(uint8_t*)0x7fff001feddd = t452;
    *(uint8_t*)0x7fff001feddc = t453;
    *(uint8_t*)0x7fff001feddb = t454;
    *(uint8_t*)0x7fff001fedda = t455;
    *(uint8_t*)0x7fff001fedd9 = t456;
    *(uint64_t*)0x7fff001fedd8 = v3512;

    // 0x1806de48b: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x7f;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xb6;
    *(uint64_t*)0x7fff001fedb8 = v3525;

    // 0x1806de494: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t457;
    *(uint8_t*)0x7fff001fed4e = t458;
    *(uint8_t*)0x7fff001fed4d = t459;
    *(uint8_t*)0x7fff001fed4c = t460;
    *(uint8_t*)0x7fff001fed4b = t461;
    *(uint8_t*)0x7fff001fed4a = t462;
    *(uint8_t*)0x7fff001fed49 = t463;
    *(uint64_t*)0x7fff001fed48 = v3538;

    // 0x1806de4a3: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t464;
    *(uint8_t*)0x7fff001fed3e = t465;
    *(uint8_t*)0x7fff001fed3d = t466;
    *(uint8_t*)0x7fff001fed3c = t467;
    *(uint8_t*)0x7fff001fed3b = t468;
    *(uint8_t*)0x7fff001fed3a = t469;
    *(uint8_t*)0x7fff001fed39 = t470;
    *(uint64_t*)0x7fff001fed38 = v3551;

    // 0x1806de4b2: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t471;
    *(uint8_t*)0x7fff001fed36 = t472;
    *(uint8_t*)0x7fff001fed35 = t473;
    *(uint8_t*)0x7fff001fed34 = t474;
    *(uint8_t*)0x7fff001fed33 = t475;
    *(uint8_t*)0x7fff001fed32 = t476;
    *(uint8_t*)0x7fff001fed31 = t477;
    *(uint64_t*)0x7fff001fed30 = v3564;

    // 0x1806de4c1: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t478;
    *(uint8_t*)0x7fff001fed56 = t479;
    *(uint8_t*)0x7fff001fed55 = t480;
    *(uint8_t*)0x7fff001fed54 = t481;
    *(uint8_t*)0x7fff001fed53 = t482;
    *(uint8_t*)0x7fff001fed52 = t483;
    *(uint8_t*)0x7fff001fed51 = t484;
    *(uint64_t*)0x7fff001fed50 = v3577;

    // 0x1806de4d0: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3590;

    // 0x1806de4df: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3603;

    // 0x1806de4ee: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3616;

    // 0x1806de4fd: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3629;

    // 0x1806de50c: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3642;

    // 0x1806de521: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3657;

    // 0x1806de52d: mov dword ptr [rbp - 0x84], eax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x1806de578: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x1806de641: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1806de67d: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x2246c9ac3b12967b;

    // 0x1806de688: mov dword ptr [rbp - 0x7c], ecx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x1806de6ad: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x69;
    *(uint8_t*)0x7fff001fed96 = 0x5b;
    *(uint8_t*)0x7fff001fed95 = 0xd2;
    *(uint8_t*)0x7fff001fed94 = 0x93;
    *(uint8_t*)0x7fff001fed93 = 0x17;
    *(uint8_t*)0x7fff001fed92 = 0x9;
    *(uint8_t*)0x7fff001fed91 = 0x42;
    *(uint64_t*)0x7fff001fed90 = v4102;

    // 0x1806de6f5: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4082;

    // 0x1806de741: mov ecx, esi
    *(bytes<0>*)<sym> = t485;

    // 0x1806de772: mov ecx, esi
    *(bytes<0>*)<sym> = t486;

    // 0x1806de7a8: mov ecx, esi
    *(bytes<0>*)<sym> = t487;

    // 0x1806de7e7: mov ecx, esi
    *(bytes<0>*)<sym> = t488;

    // 0x1806de80b: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4517;

    // 0x1806de813: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4532;

    // 0x1806de81b: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4547;

    // 0x1806de822: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t489;
    *(uint8_t*)0x7fff001fed46 = t490;
    *(uint8_t*)0x7fff001fed45 = t491;
    *(uint8_t*)0x7fff001fed44 = t492;
    *(uint8_t*)0x7fff001fed43 = t493;
    *(uint8_t*)0x7fff001fed42 = t494;
    *(uint8_t*)0x7fff001fed41 = t495;
    *(uint64_t*)0x7fff001fed40 = v4562;

    // 0x1806de860: mov ecx, esi
    *(bytes<0>*)<sym> = t496;

    // 0x1806de87b: cmp r12, rcx
    *(bytes<0>*)<sym> = t497;

    // 0x1806de8bd: and eax, r9d
    *(bytes<0>*)<sym> = t498;

    // 0x1806de8c0: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t499;
    *(uint8_t*)0x7fff001fed5e = t500;
    *(uint8_t*)0x7fff001fed5d = t501;
    *(uint8_t*)0x7fff001fed5c = t502;
    *(uint8_t*)0x7fff001fed5b = t503;
    *(uint8_t*)0x7fff001fed5a = t504;
    *(uint8_t*)0x7fff001fed59 = t505;
    *(uint64_t*)0x7fff001fed58 = v4752;

    // 0x1806de96d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4948;

    // 0x1806de9be: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806de9f4: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5108;

    // 0x1806dea40: mov ecx, esi
    *(bytes<0>*)<sym> = t506;

    // 0x1806dea6c: mov ecx, esi
    *(bytes<0>*)<sym> = t507;

    // 0x1806deaa3: mov ecx, esi
    *(bytes<0>*)<sym> = t508;

    // 0x1806deaf8: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = 0x20;

    // 0x1806deaff: mov ecx, esi
    *(bytes<0>*)<sym> = t509;

    // 0x1806deb1e: cmp r13, rax
    *(bytes<0>*)<sym> = t510;

    // 0x1806deb4b: mov ecx, esi
    *(bytes<0>*)<sym> = t511;

    // 0x1806deb50: movzx ecx, r9b
    *(bytes<0>*)<sym> = t512;
    *(bytes<0>*)<sym> = t513;

    // 0x1806deb54: and r8d, ecx
    *(bytes<0>*)<sym> = t514;

    // 0x1806deb57: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t515;
    *(uint8_t*)0x7fff001fed76 = t516;
    *(uint8_t*)0x7fff001fed75 = t517;
    *(uint8_t*)0x7fff001fed74 = t518;
    *(uint8_t*)0x7fff001fed73 = t519;
    *(uint8_t*)0x7fff001fed72 = t520;
    *(uint8_t*)0x7fff001fed71 = t521;
    *(uint64_t*)0x7fff001fed70 = v5530;

    // 0x1806deb68: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = t522;
    *(uint8_t*)0x7fff001fed66 = t523;
    *(uint8_t*)0x7fff001fed65 = t524;
    *(uint8_t*)0x7fff001fed64 = t525;
    *(uint8_t*)0x7fff001fed63 = t526;
    *(uint8_t*)0x7fff001fed62 = t527;
    *(uint8_t*)0x7fff001fed61 = t528;
    *(uint64_t*)0x7fff001fed60 = v5559;

    // 0x1806debae: mov ecx, r13d
    *(bytes<0>*)<sym> = t529;

    // 0x1806debb4: mov ecx, esi
    *(bytes<0>*)<sym> = t530;

    // 0x1806debe1: mov ecx, r13d
    *(bytes<0>*)<sym> = t529;

    // 0x1806debe7: mov ecx, esi
    *(bytes<0>*)<sym> = t531;

    // 0x1806dec0d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5756;

    // 0x1806dec25: cmp r15, rax
    *(bytes<0>*)<sym> = t532;

    // 0x1806dec3a: mov qword ptr [rcx + rbx], rax
    *(uint8_t*)0x7fff001fecf7 = 0x69;
    *(uint8_t*)0x7fff001fecf6 = 0x5b;
    *(uint8_t*)0x7fff001fecf5 = 0xd2;
    *(uint8_t*)0x7fff001fecf4 = 0x93;
    *(uint8_t*)0x7fff001fecf3 = 0x17;
    *(uint8_t*)0x7fff001fecf2 = 0x9;
    *(uint8_t*)0x7fff001fecf1 = 0x42;
    *(uint64_t*)0x7fff001fecf0 = v5790;

    // 0x1806dec65: mov ecx, r13d
    *(bytes<0>*)<sym> = t529;

    // 0x1806dec6b: mov ecx, esi
    *(bytes<0>*)<sym> = t533;

    // 0x1806dec98: cmp r15, rax
    *(bytes<0>*)<sym> = t534;

    // 0x1806dec9e: mov r14d, ecx
    *(bytes<0>*)<sym> = t535;

    // 0x1806deca1: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = t535;

    // 0x1806decc2: mov ecx, r13d
    *(bytes<0>*)<sym> = t529;

    // 0x1806decc8: mov ecx, esi
    *(bytes<0>*)<sym> = t536;

    // 0x1806decd4: mov ebx, edx
    *(bytes<0>*)<sym> = t537;

    // 0x1806deceb: cmp r10, rax
    *(bytes<0>*)<sym> = t538;

    // 0x1806decf1: mov r10d, ecx
    *(bytes<0>*)<sym> = t539;

    // 0x1806decf4: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = t539;

    // 0x1806ded18: mov ecx, r13d
    *(bytes<0>*)<sym> = t529;

    // 0x1806ded1e: mov ecx, esi
    *(bytes<0>*)<sym> = t540;

    // 0x1806ded2d: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t541;
    *(uint8_t*)0x7fff001fede6 = t542;
    *(uint8_t*)0x7fff001fede5 = t543;
    *(uint8_t*)0x7fff001fede4 = t544;
    *(uint8_t*)0x7fff001fede3 = t545;
    *(uint8_t*)0x7fff001fede2 = t546;
    *(uint8_t*)0x7fff001fede1 = t547;
    *(uint64_t*)0x7fff001fede0 = v6085;

    // 0x1806ded55: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6127;

    // 0x1806ded94: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6213;

    // 0x1806ded9b: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t548;
    *(uint8_t*)0x7fff001fee26 = t549;
    *(uint8_t*)0x7fff001fee25 = t550;
    *(uint8_t*)0x7fff001fee24 = t551;
    *(uint8_t*)0x7fff001fee23 = t552;
    *(uint8_t*)0x7fff001fee22 = t553;
    *(uint8_t*)0x7fff001fee21 = t554;
    *(uint64_t*)0x7fff001fee20 = v6237;

    // 0x1806dede1: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6320;

    // 0x1806dedfc: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t555;
    *(uint8_t*)0x7fff001fed7e = t556;
    *(uint8_t*)0x7fff001fed7d = t557;
    *(uint8_t*)0x7fff001fed7c = t558;
    *(uint8_t*)0x7fff001fed7b = t559;
    *(uint8_t*)0x7fff001fed7a = t560;
    *(uint8_t*)0x7fff001fed79 = t561;
    *(uint64_t*)0x7fff001fed78 = v6359;

    // 0x1806dee82: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0xf3;
    *(uint8_t*)0x7fff001fedde = 0x65;
    *(uint8_t*)0x7fff001feddd = 0x5e;
    *(uint8_t*)0x7fff001feddc = 0x13;
    *(uint8_t*)0x7fff001feddb = 0xab;
    *(uint8_t*)0x7fff001fedda = 0xe3;
    *(uint8_t*)0x7fff001fedd9 = 0xf9;
    *(uint64_t*)0x7fff001fedd8 = v6509;

    // 0x1806deeaa: and eax, r11d
    *(bytes<0>*)<sym> = t562;

    // 0x1806deeb0: lea edx, [rdi + rax*2]
    *(bytes<0>*)<sym> = t563;

    // 0x1806deeb3: lea eax, [r8 + r11]
    *(bytes<0>*)<sym> = t564;

    // 0x1806deeb9: sub eax, edx
    *(bytes<0>*)<sym> = t565;

    // 0x1806deec9: and edx, esi
    *(bytes<0>*)<sym> = t566;

    // 0x1806deee0: mov ebx, r11d
    *(bytes<0>*)<sym> = t567;

    // 0x1806deee8: and ebx, esi
    *(bytes<0>*)<sym> = t568;

    // 0x1806deeea: and ecx, esi
    *(bytes<0>*)<sym> = t569;

    // 0x1806deeec: and eax, esi
    *(bytes<0>*)<sym> = t570;

    // 0x1806def02: lea r14d, [r10 + rsi]
    *(bytes<0>*)<sym> = t571;

    // 0x1806def06: and esi, r15d
    *(bytes<0>*)<sym> = t572;

    // 0x1806def0b: cmp ebx, ecx
    *(bytes<0>*)<sym> = t573;

    // 0x1806def14: cmp eax, ecx
    *(bytes<0>*)<sym> = t574;

    // 0x1806def1a: add r14d, edi
    *(bytes<0>*)<sym> = t575;

    // 0x1806def20: and ebx, r15d
    *(bytes<0>*)<sym> = t576;

    // 0x1806def23: sub r14d, edx
    *(bytes<0>*)<sym> = t577;

    // 0x1806def26: sub r14d, r9d
    *(bytes<0>*)<sym> = t578;

    // 0x1806def29: and r15d, r14d
    *(bytes<0>*)<sym> = t579;

    // 0x1806def41: and r11d, r8d
    *(bytes<0>*)<sym> = t580;

    // 0x1806def4c: cmp esi, ebx
    *(bytes<0>*)<sym> = t581;

    // 0x1806def52: add r10d, edi
    *(bytes<0>*)<sym> = t582;

    // 0x1806def55: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t583;

    // 0x1806def66: cmp r15d, ebx
    *(bytes<0>*)<sym> = t584;

    // 0x1806def74: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001fee47 = t585;
    *(uint8_t*)0x7fff001fee46 = t586;
    *(uint8_t*)0x7fff001fee45 = t587;
    *(uint8_t*)0x7fff001fee44 = t588;
    *(uint8_t*)0x7fff001fee43 = t589;
    *(uint8_t*)0x7fff001fee42 = t590;
    *(uint8_t*)0x7fff001fee41 = t591;
    *(uint64_t*)0x7fff001fee40 = v6882;

    // 0x1806def7e: mov qword ptr [rsi + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t592;
    *(uint8_t*)0x7fff001fee7e = t593;
    *(uint8_t*)0x7fff001fee7d = t594;
    *(uint8_t*)0x7fff001fee7c = t595;
    *(uint8_t*)0x7fff001fee7b = t596;
    *(uint8_t*)0x7fff001fee7a = t597;
    *(uint8_t*)0x7fff001fee79 = t598;
    *(uint64_t*)0x7fff001fee78 = v6895;

    // 0x1806def85: add edx, r9d
    *(bytes<0>*)<sym> = t599;

    // 0x1806def88: neg edx
    *(bytes<0>*)<sym> = t600;

    // 0x1806def8a: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t601;

    // 0x1806defb2: movzx ecx, cl
    *(bytes<0>*)<sym> = t602;
    *(bytes<0>*)<sym> = t603;

    // 0x1806df098: mov qword ptr [r11 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t604;
    *(uint8_t*)0x7fff001feebe = t605;
    *(uint8_t*)0x7fff001feebd = t606;
    *(uint8_t*)0x7fff001feebc = t607;
    *(uint8_t*)0x7fff001feebb = t608;
    *(uint8_t*)0x7fff001feeba = t609;
    *(uint8_t*)0x7fff001feeb9 = t610;
    *(uint64_t*)0x7fff001feeb8 = v7265;

    // 0x1806df135: mov qword ptr [r11 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t611;
    *(uint8_t*)0x7fff001feec6 = t612;
    *(uint8_t*)0x7fff001feec5 = t613;
    *(uint8_t*)0x7fff001feec4 = t614;
    *(uint8_t*)0x7fff001feec3 = t615;
    *(uint8_t*)0x7fff001feec2 = t616;
    *(uint8_t*)0x7fff001feec1 = t617;
    *(uint64_t*)0x7fff001feec0 = v7464;

    // 0x1806df16a: mov qword ptr [rsi + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t618;
    *(uint8_t*)0x7fff001feee6 = t619;
    *(uint8_t*)0x7fff001feee5 = t620;
    *(uint8_t*)0x7fff001feee4 = t621;
    *(uint8_t*)0x7fff001feee3 = t622;
    *(uint8_t*)0x7fff001feee2 = t623;
    *(uint8_t*)0x7fff001feee1 = t624;
    *(uint64_t*)0x7fff001feee0 = v7540;

    // 0x1806df19b: mov edx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t539;

    // 0x1806df1a7: mov r13d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t535;

    // 0x1806df1dc: mov qword ptr [r12 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v7667;

    // 0x1806df1e4: mov qword ptr [r12 + 0x148], rcx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v7675;

    // 0x1806df204: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7721;

    // 0x1806df23d: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7774;

    // 0x1806df245: mov qword ptr [r12 + 0x188], rcx
    *(uint64_t*)0x7fff001fefc8 = v7782;

    // 0x1806df2c7: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t625;
    *(uint8_t*)0x7fff001fefde = t626;
    *(uint8_t*)0x7fff001fefdd = t627;
    *(uint8_t*)0x7fff001fefdc = t628;
    *(uint8_t*)0x7fff001fefdb = t629;
    *(uint8_t*)0x7fff001fefda = t630;
    *(uint8_t*)0x7fff001fefd9 = t631;
    *(uint64_t*)0x7fff001fefd8 = v7924;

    // 0x1803c33b9: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x33;
    *(uint64_t*)0x7fff001fee38 = 0x1803c33be;

    // 0x1803c33c6: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x33;
    *(uint64_t*)0x7fff001feff8 = 0x1803c33cb;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t632;
    *(uint8_t*)0x7fff001feff6 = t633;
    *(uint8_t*)0x7fff001feff5 = t634;
    *(uint8_t*)0x7fff001feff4 = t635;
    *(uint8_t*)0x7fff001feff3 = t636;
    *(uint8_t*)0x7fff001feff2 = t637;
    *(uint8_t*)0x7fff001feff1 = t638;
    *(uint64_t*)0x7fff001feff0 = v8193;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t639;
    *(uint8_t*)0x7fff001fefee = t640;
    *(uint8_t*)0x7fff001fefed = t641;
    *(uint8_t*)0x7fff001fefec = t642;
    *(uint8_t*)0x7fff001fefeb = t643;
    *(uint8_t*)0x7fff001fefea = t644;
    *(uint8_t*)0x7fff001fefe9 = t645;
    *(uint64_t*)0x7fff001fefe8 = v8197;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v8207;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t646;
    *(uint8_t*)0x7fff001fefde = t647;
    *(uint8_t*)0x7fff001fefdd = t648;
    *(uint8_t*)0x7fff001fefdc = t649;
    *(uint8_t*)0x7fff001fefdb = t650;
    *(uint8_t*)0x7fff001fefda = t651;
    *(uint8_t*)0x7fff001fefd9 = t652;
    *(uint64_t*)0x7fff001fefd8 = v8213;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t653;
    *(uint8_t*)0x7fff001fefd6 = t654;
    *(uint8_t*)0x7fff001fefd5 = t655;
    *(uint8_t*)0x7fff001fefd4 = t656;
    *(uint8_t*)0x7fff001fefd3 = t657;
    *(uint8_t*)0x7fff001fefd2 = t658;
    *(uint8_t*)0x7fff001fefd1 = t659;
    *(uint64_t*)0x7fff001fefd0 = v8171;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t660;
    *(uint8_t*)0x7fff001fefce = t661;
    *(uint8_t*)0x7fff001fefcd = t662;
    *(uint8_t*)0x7fff001fefcc = t663;
    *(uint8_t*)0x7fff001fefcb = t664;
    *(uint8_t*)0x7fff001fefca = t665;
    *(uint8_t*)0x7fff001fefc9 = t666;
    *(uint64_t*)0x7fff001fefc8 = v8205;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xfebfde31737eb84a: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t667;
    *(uint8_t*)0xc95caafe40ff0a90 = t667;

    // 0xfebfde31737eb84c: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t668;
    *(uint8_t*)0xc95caafe40ff0a90 = t668;

    // 0xfebfde31737eb84e: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t669;
    *(uint8_t*)0xc95caafe40ff0a90 = t669;

    // 0xfebfde31737eb850: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t670;
    *(uint8_t*)0xc95caafe40ff0a90 = t670;

    // 0xfebfde31737eb852: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t671;
    *(uint8_t*)0xc95caafe40ff0a90 = t671;

    // 0xfebfde31737eb854: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t672;
    *(uint8_t*)0xc95caafe40ff0a90 = t672;

    // 0xfebfde31737eb856: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t673;
    *(uint8_t*)0xc95caafe40ff0a90 = t673;

    // 0xfebfde31737eb858: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t674;
    *(uint8_t*)0xc95caafe40ff0a90 = t674;

    // 0xfebfde31737eb85a: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t675;
    *(uint8_t*)0xc95caafe40ff0a90 = t675;

    // 0xfebfde31737eb85c: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t676;
    *(uint8_t*)0xc95caafe40ff0a90 = t676;

    // 0xfebfde31737eb85e: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t677;
    *(uint8_t*)0xc95caafe40ff0a90 = t677;

    // 0xfebfde31737eb860: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t678;
    *(uint8_t*)0xc95caafe40ff0a90 = t678;

    // 0xfebfde31737eb862: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t679;
    *(uint8_t*)0xc95caafe40ff0a90 = t679;

    // 0xfebfde31737eb864: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t680;
    *(uint8_t*)0xc95caafe40ff0a90 = t680;

    // 0xfebfde31737eb866: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t681;
    *(uint8_t*)0xc95caafe40ff0a90 = t681;

    // 0xfebfde31737eb868: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t682;
    *(uint8_t*)0xc95caafe40ff0a90 = t682;

    // 0xfebfde31737eb86a: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t683;
    *(uint8_t*)0xc95caafe40ff0a90 = t683;

    // 0xfebfde31737eb86c: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t684;
    *(uint8_t*)0xc95caafe40ff0a90 = t684;

    // 0xfebfde31737eb86e: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t685;
    *(uint8_t*)0xc95caafe40ff0a90 = t685;

    // 0xfebfde31737eb870: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t686;
    *(uint8_t*)0xc95caafe40ff0a90 = t686;

    // 0xfebfde31737eb872: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t687;
    *(uint8_t*)0xc95caafe40ff0a90 = t687;

    // 0xfebfde31737eb874: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t688;
    *(uint8_t*)0xc95caafe40ff0a90 = t688;

    // 0xfebfde31737eb876: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t689;
    *(uint8_t*)0xc95caafe40ff0a90 = t689;

    // 0xfebfde31737eb878: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t690;
    *(uint8_t*)0xc95caafe40ff0a90 = t690;

    // 0xfebfde31737eb87a: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t691;
    *(uint8_t*)0xc95caafe40ff0a90 = t691;

    // 0xfebfde31737eb87c: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t692;
    *(uint8_t*)0xc95caafe40ff0a90 = t692;

    // 0xfebfde31737eb87e: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t693;
    *(uint8_t*)0xc95caafe40ff0a90 = t693;

    // 0xfebfde31737eb880: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t694;
    *(uint8_t*)0xc95caafe40ff0a90 = t694;

    // 0xfebfde31737eb882: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t695;
    *(uint8_t*)0xc95caafe40ff0a90 = t695;

    // 0xfebfde31737eb884: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t696;
    *(uint8_t*)0xc95caafe40ff0a90 = t696;

    // 0xfebfde31737eb886: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t697;
    *(uint8_t*)0xc95caafe40ff0a90 = t697;

    // 0xfebfde31737eb888: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t698;
    *(uint8_t*)0xc95caafe40ff0a90 = t698;

    // 0xfebfde31737eb88a: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t699;
    *(uint8_t*)0xc95caafe40ff0a90 = t699;

    // 0xfebfde31737eb88c: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t700;
    *(uint8_t*)0xc95caafe40ff0a90 = t700;

    // 0xfebfde31737eb88e: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t701;
    *(uint8_t*)0xc95caafe40ff0a90 = t701;

    // 0xfebfde31737eb890: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t702;
    *(uint8_t*)0xc95caafe40ff0a90 = t702;

    // 0xfebfde31737eb892: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t703;
    *(uint8_t*)0xc95caafe40ff0a90 = t703;

    // 0xfebfde31737eb894: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t704;
    *(uint8_t*)0xc95caafe40ff0a90 = t704;

    // 0xfebfde31737eb896: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t705;
    *(uint8_t*)0xc95caafe40ff0a90 = t705;

    // 0xfebfde31737eb898: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t706;
    *(uint8_t*)0xc95caafe40ff0a90 = t706;

    // 0xfebfde31737eb89a: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t707;
    *(uint8_t*)0xc95caafe40ff0a90 = t707;

    // 0xfebfde31737eb89c: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t708;
    *(uint8_t*)0xc95caafe40ff0a90 = t708;

    // 0xfebfde31737eb89e: add byte ptr [rax], al
    *(uint8_t*)0xc95caafe40ff0a90 = t709;
    *(uint8_t*)0xc95caafe40ff0a90 = t709;
```
