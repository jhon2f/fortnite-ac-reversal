# Devirtualized pseudocode — chain bdll_1803e4317

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e4317` |
| seed | `0xbd42df8dd1b92882` |
| insns_emulated | `4000` |
| expected_insns | `5730` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1815352e0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3662 |
| raw mem_writes | 1918 |
| stmts after lifting | 5580 |
| constant-only writes before fold | 3967 |
| constant-only writes after fold  | 3967 |
| byte-stores coalesced | 188 |
| stmts killed by DCE | 2918 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x3fff
   rcx = 0x7
   rdx = 0x7ff
   r12 = 0x38bb9e6f55a8cecd
   r13 = 0x0
   rsp = 0x7fff001feb80
   rip = 0x1815352e4
```

## CSE common sub-expressions

```
    t1 = (v3495 * v3018)
    t2 = zext<?>(v3501)
    t3 = zext<?>(v3504)
    t4 = zext<?>(v3521)
    t5 = zext<?>(v3526)
    t6 = (v3554 >> 0x17)
    t7 = zext<?>(v3563)
    t8 = zext<?>(v3566)
    t9 = concat(0x0, (((~(v3583) & ~(v3587)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3591)
   t11 = zext<?>(v3600)
   t12 = (v3601 << 0x17)
   t13 = (v3527 | v3605)
   t14 = zext<?>(v3619)
   t15 = (v3634 >> 0x2e)
   t16 = zext<?>(v3643)
   t17 = concat(0x0, (((~(v3661) & ~(v3665)) == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, ((v3681 == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v3685)
   t20 = zext<?>(v3693)
   t21 = zext<?>(v3701)
   t22 = (v3612 & v3710)
   t23 = (v3729 + v3712)
   t24 = (v3702 << 0x2e)
   t25 = (v3737 + v3745)
   t26 = zext<?>(v3989)
   t27 = zext<?>(v3998)
   t28 = concat(0x0, (((~(v4039) & ~(v4043)) == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v4047)
   t30 = zext<?>(v4056)
   t31 = (v4057 << 0x17)
   t32 = (v3999 | v4067)
   t33 = zext<?>(v4088)
   t34 = zext<?>(v4097)
   t35 = concat(0x0, (((~(v4114) & ~(v4118)) == 1) ? 0x1 : 0x0))
   t36 = concat(0x0, ((v4134 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v4138)
   t38 = zext<?>(v4146)
   t39 = zext<?>(v4154)
   t40 = (v4155 << 0x2e)
   t41 = (v4074 & v3954)
   t42 = (v4170 - v3963)
   t43 = (v4177 + v4163)
   t44 = (v4815 ^ v4811)
   t45 = (v4817 * v4811)
   t46 = (v4828 >> 0x3c)
   t47 = (v4837 >> 0x20)
   t48 = (v4839 >> (zext<64>(extract<7:0>(v4830)) & 0x3f))
   t49 = (v4846 ^ v4824)
   t50 = (v4867 * v4811)
   t51 = (v4880 ^ v4878)
   t52 = (v4882 * v4878)
   t53 = (v4893 >> 0x3c)
   t54 = (v4902 >> 0x20)
   t55 = (v4904 >> (zext<64>(extract<7:0>(v4895)) & 0x3f))
   t56 = (v4911 ^ v4889)
   t57 = (v4918 * v4878)
   t58 = (v4874 ^ v4925)
   t59 = (v4936 + v4929)
   t60 = (v4948 ^ v4946)
   t61 = (v4950 * v4946)
   t62 = (v4961 >> 0x3c)
   t63 = (v4970 >> 0x20)
   t64 = (v4972 >> (zext<64>(extract<7:0>(v4963)) & 0x3f))
   t65 = (v4979 ^ v4957)
   t66 = (v4986 * v4946)
   t67 = (v4993 ^ v4925)
   t68 = (v5006 ^ v5004)
   t69 = (v5008 * v5004)
   t70 = (v5019 >> 0x3c)
   t71 = (v5028 >> 0x20)
   t72 = (v5030 >> (zext<64>(extract<7:0>(v5021)) & 0x3f))
   t73 = (v5044 ^ v4997)
   t74 = (v5037 ^ v5015)
   t75 = (v5053 * v5004)
   t76 = (v5060 ^ v4925)
   t77 = (v5071 ^ v5064)
   t78 = (v5073 | v5046)
   t79 = concat(0x0, ((v5092 == 1) ? 0x1 : 0x0))
   t80 = (v5098 ^ v5096)
   t81 = (v5100 * v5096)
   t82 = (v5111 >> 0x3c)
   t83 = (v5120 >> 0x20)
   t84 = (v5122 >> (zext<64>(extract<7:0>(v5113)) & 0x3f))
   t85 = (v5129 ^ v5107)
   t86 = (v5136 * v5096)
   t87 = (v5143 ^ v4925)
   t88 = concat(0x0, ((v5162 == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v5168)
   t90 = (v5176 * v4938)
   t91 = (v5402 - v5224)
   t92 = (v5404 + 0x2ed2e)
   t93 = (v5431 + v5224)
   t94 = (v5618 - v5610)
   t95 = (v5628 + v5620)
   t96 = (v5642 ^ v5638)
   t97 = (v5644 * v5638)
   t98 = (v5655 >> 0x3c)
   t99 = (v5664 >> 0x20)
  t100 = (v5666 >> (zext<64>(extract<7:0>(v5657)) & 0x3f))
  t101 = (v5673 ^ v5651)
  t102 = (v5702 * v5638)
  t103 = (v5715 ^ v5713)
  t104 = (v5717 * v5713)
  t105 = (v5728 >> 0x3c)
  t106 = (v5737 >> 0x20)
  t107 = (v5739 >> (zext<64>(extract<7:0>(v5730)) & 0x3f))
  t108 = (v5746 ^ v5724)
  t109 = (v5753 * v5713)
  t110 = (v5709 ^ v5760)
  t111 = (v5773 ^ v5771)
  t112 = (v5775 * v5771)
  t113 = (v5786 >> 0x3c)
  t114 = (v5795 >> 0x20)
  t115 = (v5797 >> (zext<64>(extract<7:0>(v5788)) & 0x3f))
  t116 = (v5811 ^ v5764)
  t117 = (v5804 ^ v5782)
  t118 = (v5820 * v5771)
  t119 = (v5827 ^ v5760)
  t120 = (v5838 ^ v5831)
  t121 = (v5840 | v5813)
  t122 = (v5856 ^ v5854)
  t123 = (v5858 * v5854)
  t124 = (v5869 >> 0x3c)
  t125 = (v5878 >> 0x20)
  t126 = (v5880 >> (zext<64>(extract<7:0>(v5871)) & 0x3f))
  t127 = (v5887 ^ v5865)
  t128 = (v5894 * v5854)
  t129 = (v5901 ^ v5760)
  t130 = (v5912 ^ v5905)
  t131 = (v5968 - v5960)
  t132 = (v5914 | v5847)
  t133 = concat(0x0, ((v6007 == 1) ? 0x1 : 0x0))
  t134 = (v6013 ^ v6011)
  t135 = (v6015 * v6011)
  t136 = (v6026 >> 0x3c)
  t137 = (v6035 >> 0x20)
  t138 = (v6037 >> (zext<64>(extract<7:0>(v6028)) & 0x3f))
  t139 = (v6044 ^ v6022)
  t140 = (v6051 * v6011)
  t141 = (v6058 ^ v5760)
  t142 = (v6080 - v5960)
  t143 = (v6082 - v5991)
  t144 = (v6098 + v6090)
  t145 = zext<?>(v6108)
  t146 = (v6100 * v6109)
  t147 = (v5991 + v6127)
  t148 = (v6131 + v5960)
  t149 = (v6152 - v6144)
  t150 = (v6162 * v3018)
  t151 = (v6170 ^ v6168)
  t152 = (v6172 * v6168)
  t153 = (v6183 >> 0x3c)
  t154 = (v6192 >> 0x20)
  t155 = (v6194 >> (zext<64>(extract<7:0>(v6185)) & 0x3f))
  t156 = (v6210 ^ v6208)
  t157 = (v6212 * v6208)
  t158 = (v6223 >> 0x3c)
  t159 = (v6232 >> 0x20)
  t160 = (v6234 >> (zext<64>(extract<7:0>(v6225)) & 0x3f))
  t161 = (v6201 ^ v6179)
  t162 = (v6248 * v6168)
  t163 = (v6241 ^ v6219)
  t164 = (v6259 * v6208)
  t165 = (v6255 ^ v6266)
  t166 = concat(extract<63:8>(v6298), ((v6313 == 1) ? 0x1 : 0x0))
  t167 = (v6323 ^ v6321)
  t168 = (v6325 * v6321)
  t169 = (v6336 >> 0x3c)
  t170 = (v6345 >> 0x20)
  t171 = (v6347 >> (zext<64>(extract<7:0>(v6338)) & 0x3f))
  t172 = (v6354 ^ v6332)
  t173 = (v6361 * v6321)
  t174 = (v6368 ^ v6266)
  t175 = concat(0x388d3736aa2c57, ((v6387 == 1) ? 0x1 : 0x0))
  t176 = (v6397 ^ v6395)
  t177 = (v6399 * v6395)
  t178 = (v6410 >> 0x3c)
  t179 = (v6419 >> 0x20)
  t180 = (v6421 >> (zext<64>(extract<7:0>(v6412)) & 0x3f))
  t181 = (v6428 ^ v6406)
  t182 = (v6435 * v6395)
  t183 = (v6442 ^ v6266)
  t184 = concat(0x17a018, ((v6461 == 1) ? 0x1 : 0x0))
  t185 = (v6471 ^ v6469)
  t186 = (v6473 * v6469)
  t187 = (v6484 >> 0x3c)
  t188 = (v6493 >> 0x20)
  t189 = (v6495 >> (zext<64>(extract<7:0>(v6486)) & 0x3f))
  t190 = (v6502 ^ v6480)
  t191 = (v6509 * v6469)
  t192 = (v6516 ^ v6266)
  t193 = (v6520 - v5960)
  t194 = (v6527 - v5991)
  t195 = (v6535 - v6127)
  t196 = (v6559 + v6551)
  t197 = (v6569 + v6571)
  t198 = (v6592 + v6573)
  t199 = (v6602 + v6131)
  t200 = zext<?>(v6626)
  t201 = concat(extract<63:8>(v6627), (((v6387 == 1) ? 0x1 : 0x0) & ((v6313 == 1) ? 0x1 : 0x0)))
  t202 = concat(extract<63:8>(v6627), ((((v6387 == 1) ? 0x1 : 0x0) & ((v6313 == 1) ? 0x1 : 0x0)) & ((v6461 == 1) ? 0x1 : 0x0)))
  t203 = zext<?>(v6644)
  t204 = (v6618 + v6671)
  t205 = (v6702 ^ v6700)
  t206 = (v6704 * v6700)
  t207 = (v6715 >> 0x3c)
  t208 = (v6724 >> 0x20)
  t209 = (v6726 >> (zext<64>(extract<7:0>(v6717)) & 0x3f))
  t210 = (v6733 ^ v6711)
  t211 = (v6740 * v6700)
  t212 = (v6164 ^ v6762)
  t213 = (v6764 * v6762)
  t214 = (v6775 >> 0x3c)
  t215 = (v6784 >> 0x20)
  t216 = (v6786 >> (zext<64>(extract<7:0>(v6777)) & 0x3f))
  t217 = (v6793 ^ v6771)
  t218 = (v6800 * v6762)
  t219 = (v6807 ^ v6747)
  t220 = (v6840 ^ v6822)
  t221 = (v6849 + v6842)
  t222 = zext<?>(v6859)
  t223 = zext<?>(v6864)
  t224 = zext<?>(v6874)
  t225 = zext<?>(v6877)
  t226 = (v6885 >> 0x17)
  t227 = zext<?>(v6894)
  t228 = zext<?>(v6897)
  t229 = concat(0x0, (((~(v6916) & ~(v6920)) == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v6926)
  t231 = zext<?>(v6935)
  t232 = (v6936 << 0x17)
  t233 = (v6878 | v6948)
  t234 = (v6851 >> 0x2e)
  t235 = zext<?>(v6969)
  t236 = zext<?>(v6978)
  t237 = concat(0x0, (((~(v6995) & ~(v6999)) == 1) ? 0x1 : 0x0))
  t238 = concat(0x0, ((v7015 == 1) ? 0x1 : 0x0))
  t239 = zext<?>(v7019)
  t240 = zext<?>(v7027)
  t241 = zext<?>(v7035)
  t242 = (v7036 << 0x2e)
  t243 = (v6955 & v7051)
  t244 = (v7053 | v7044)
  t245 = (v7067 - v7069)
  t246 = concat(extract<63:8>(v6898), 0x0)
  t247 = zext<?>(v7283)
  t248 = concat(extract<63:8>(v7284), 0x0)
  t249 = concat(extract<63:8>(v7284), 0x1)
  t250 = zext<?>(v7370)
  t251 = concat(extract<63:8>(v7371), 0x0)
  t252 = concat(0x0, ((v6387 == 1) ? 0x1 : 0x0))
  t253 = concat(0x0, (((v6387 == 1) ? 0x1 : 0x0) & ((v6461 == 1) ? 0x1 : 0x0)))
  t254 = concat(0x0, ((((v6387 == 1) ? 0x1 : 0x0) & ((v6461 == 1) ? 0x1 : 0x0)) & ((v6313 == 1) ? 0x1 : 0x0)))
  t255 = zext<?>(v9651)
  t256 = (v9627 | v6109)
  t257 = (v9727 * v9682)
  t258 = (v9719 * v9682)
  t259 = extract<127:64>((0xfb8bd158facc19e7 * zext<?>(v9682)))
  t260 = (v9751 + v9746)
  t261 = (v9750 + v9543)
  t262 = ((v9755 + v9563) + zext<?>(v9765))
  t263 = -(v9803)
  t264 = -(v9846)
  t265 = (v9862 + v7060)
  t266 = (v9901 ^ v6822)
  t267 = (v9910 + v9903)
  t268 = zext<?>(v9920)
  t269 = zext<?>(v9925)
  t270 = zext<?>(v9933)
  t271 = zext<?>(v9942)
  t272 = zext<?>(v9947)
  t273 = (v9965 >> 0x16)
  t274 = zext<?>(v9974)
  t275 = zext<?>(v9993)
  t276 = zext<?>(v10001)
  t277 = (v10018 >> 0x17)
  t278 = zext<?>(v10027)
  t279 = concat(0x0, (((~(v10046) & ~(v10050)) == 1) ? 0x1 : 0x0))
  t280 = concat(0x0, (((~(v10063) & ~(v10067)) == 1) ? 0x1 : 0x0))
  t281 = zext<?>(v10071)
  t282 = zext<?>(v10082)
  t283 = zext<?>(v10091)
  t284 = (v10092 << 0x17)
  t285 = (v10002 | v10102)
  t286 = (v9912 >> 0x2d)
  t287 = zext<?>(v10134)
  t288 = zext<?>(v10144)
  t289 = zext<?>(v10152)
  t290 = (v10125 >> 0x2e)
  t291 = concat(0x0, (((~(v10183) & ~(v10187)) == 1) ? 0x1 : 0x0))
  t292 = zext<?>(v10191)
  t293 = concat(0x0, ((v10212 == 1) ? 0x1 : 0x0))
  t294 = zext<?>(v10216)
  t295 = zext<?>(v10224)
  t296 = concat(0x0, (((~(v10241) & ~(v10245)) == 1) ? 0x1 : 0x0))
  t297 = zext<?>(v10249)
  t298 = zext<?>(v10258)
  t299 = concat(0x0, ((v10279 == 1) ? 0x1 : 0x0))
  t300 = zext<?>(v10283)
  t301 = zext<?>(v10291)
  t302 = zext<?>(v10299)
  t303 = zext<?>(v10308)
  t304 = zext<?>(v10317)
  t305 = zext<?>(v10326)
  t306 = (v10109 & v10335)
  t307 = (v10327 << 0x2e)
  t308 = (v10337 - v10351)
  t309 = (v10353 + v10344)
  t310 = (v22106 & 0xffffffffffffff00)
  t311 = (v22115 | v22108)
  t312 = (v22124 * v22117)
  t313 = (v22130 * v22117)
  t314 = (v22132 + v22104)
  t315 = (v22155 | v6109)
  t316 = (v22136 * v22185)
  t317 = (v22192 + v22126)
  t318 = extract<63:56>(v2059)
  t319 = extract<55:48>(v2059)
  t320 = extract<47:40>(v2059)
  t321 = extract<39:32>(v2059)
  t322 = extract<31:24>(v2059)
  t323 = extract<23:16>(v2059)
  t324 = extract<15:8>(v2059)
  t325 = extract<63:56>(v2050)
  t326 = extract<55:48>(v2050)
  t327 = extract<47:40>(v2050)
  t328 = extract<39:32>(v2050)
  t329 = extract<31:24>(v2050)
  t330 = extract<23:16>(v2050)
  t331 = extract<15:8>(v2050)
  t332 = extract<63:56>(v2056)
  t333 = extract<55:48>(v2056)
  t334 = extract<47:40>(v2056)
  t335 = extract<39:32>(v2056)
  t336 = extract<31:24>(v2056)
  t337 = extract<23:16>(v2056)
  t338 = extract<15:8>(v2056)
  t339 = extract<63:56>(v2048)
  t340 = extract<55:48>(v2048)
  t341 = extract<47:40>(v2048)
  t342 = extract<39:32>(v2048)
  t343 = extract<31:24>(v2048)
  t344 = extract<23:16>(v2048)
  t345 = extract<15:8>(v2048)
  t346 = extract<63:56>(v2049)
  t347 = extract<55:48>(v2049)
  t348 = extract<47:40>(v2049)
  t349 = extract<39:32>(v2049)
  t350 = extract<31:24>(v2049)
  t351 = extract<23:16>(v2049)
  t352 = extract<15:8>(v2049)
  t353 = extract<63:56>(v2055)
  t354 = extract<55:48>(v2055)
  t355 = extract<47:40>(v2055)
  t356 = extract<39:32>(v2055)
  t357 = extract<31:24>(v2055)
  t358 = extract<23:16>(v2055)
  t359 = extract<15:8>(v2055)
  t360 = extract<63:56>(v2054)
  t361 = extract<55:48>(v2054)
  t362 = extract<47:40>(v2054)
  t363 = extract<39:32>(v2054)
  t364 = extract<31:24>(v2054)
  t365 = extract<23:16>(v2054)
  t366 = extract<15:8>(v2054)
  t367 = extract<63:56>(v2051)
  t368 = extract<55:48>(v2051)
  t369 = extract<47:40>(v2051)
  t370 = extract<39:32>(v2051)
  t371 = extract<31:24>(v2051)
  t372 = extract<23:16>(v2051)
  t373 = extract<15:8>(v2051)
  t374 = extract<63:56>(v2247)
  t375 = extract<55:48>(v2247)
  t376 = extract<47:40>(v2247)
  t377 = extract<39:32>(v2247)
  t378 = extract<31:24>(v2247)
  t379 = extract<23:16>(v2247)
  t380 = extract<15:8>(v2247)
  t381 = extract<63:56>(v2058)
  t382 = extract<55:48>(v2058)
  t383 = extract<47:40>(v2058)
  t384 = extract<39:32>(v2058)
  t385 = extract<31:24>(v2058)
  t386 = extract<23:16>(v2058)
  t387 = extract<15:8>(v2058)
  t388 = extract<63:56>(v2053)
  t389 = extract<55:48>(v2053)
  t390 = extract<47:40>(v2053)
  t391 = extract<39:32>(v2053)
  t392 = extract<31:24>(v2053)
  t393 = extract<23:16>(v2053)
  t394 = extract<15:8>(v2053)
  t395 = extract<63:56>(v2057)
  t396 = extract<55:48>(v2057)
  t397 = extract<47:40>(v2057)
  t398 = extract<39:32>(v2057)
  t399 = extract<31:24>(v2057)
  t400 = extract<23:16>(v2057)
  t401 = extract<15:8>(v2057)
  t402 = extract<63:56>(v2880)
  t403 = extract<55:48>(v2880)
  t404 = extract<47:40>(v2880)
  t405 = extract<39:32>(v2880)
  t406 = extract<31:24>(v2880)
  t407 = extract<23:16>(v2880)
  t408 = extract<15:8>(v2880)
  t409 = extract<63:56>(v2992)
  t410 = extract<55:48>(v2992)
  t411 = extract<47:40>(v2992)
  t412 = extract<39:32>(v2992)
  t413 = extract<31:24>(v2992)
  t414 = extract<23:16>(v2992)
  t415 = extract<15:8>(v2992)
  t416 = extract<63:56>(v3018)
  t417 = extract<55:48>(v3018)
  t418 = extract<47:40>(v3018)
  t419 = extract<39:32>(v3018)
  t420 = extract<31:24>(v3018)
  t421 = extract<23:16>(v3018)
  t422 = extract<15:8>(v3018)
  t423 = extract<63:56>(v3031)
  t424 = extract<55:48>(v3031)
  t425 = extract<47:40>(v3031)
  t426 = extract<39:32>(v3031)
  t427 = extract<31:24>(v3031)
  t428 = extract<23:16>(v3031)
  t429 = extract<15:8>(v3031)
  t430 = extract<63:56>(v3044)
  t431 = extract<55:48>(v3044)
  t432 = extract<47:40>(v3044)
  t433 = extract<39:32>(v3044)
  t434 = extract<31:24>(v3044)
  t435 = extract<23:16>(v3044)
  t436 = extract<15:8>(v3044)
  t437 = extract<63:56>(v3057)
  t438 = extract<55:48>(v3057)
  t439 = extract<47:40>(v3057)
  t440 = extract<39:32>(v3057)
  t441 = extract<31:24>(v3057)
  t442 = extract<23:16>(v3057)
  t443 = extract<15:8>(v3057)
  t444 = extract<63:56>(v3083)
  t445 = extract<55:48>(v3083)
  t446 = extract<47:40>(v3083)
  t447 = extract<39:32>(v3083)
  t448 = extract<31:24>(v3083)
  t449 = extract<23:16>(v3083)
  t450 = extract<15:8>(v3083)
  t451 = extract<31:0>(v3497)
  t452 = (v3501 & 0x7ffffc)
  t453 = extract<31:24>(v3504)
  t454 = extract<23:16>(v3504)
  t455 = extract<15:8>(v3504)
  t456 = (v3521 & 0x7fffff)
  t457 = extract<31:0>(v3556)
  t458 = (v3563 & 0x7fffff)
  t459 = (v3504 - v3526)
  t460 = extract<31:0>(v3589)
  t461 = extract<31:0>((v3592 + v3556))
  t462 = (v3600 & 0x7fffff)
  t463 = extract<31:0>(v3636)
  t464 = (v3566 - v3619)
  t465 = (v3591 & 0x7fffff)
  t466 = (extract<31:0>(v3683) & extract<31:0>(v3589))
  t467 = (v3685 | extract<31:0>(v3667))
  t468 = (v3693 + v3643)
  t469 = (v3989 & 0x7fffff)
  t470 = (v3504 - v3998)
  t471 = extract<31:0>(v4045)
  t472 = (extract<31:0>(v3556) + v4047)
  t473 = (v4056 & 0x7fffff)
  t474 = (v3566 - v4097)
  t475 = (v4047 & 0x7fffff)
  t476 = (extract<31:0>(v4136) & extract<31:0>(v4045))
  t477 = (v4138 | extract<31:0>(v4120))
  t478 = (v4146 + v4088)
  t479 = (v5147 - v5154)
  t480 = (extract<31:0>(v5166) & extract<31:0>(v5094))
  t481 = extract<63:56>(v5224)
  t482 = extract<55:48>(v5224)
  t483 = extract<47:40>(v5224)
  t484 = extract<39:32>(v5224)
  t485 = extract<31:24>(v5224)
  t486 = extract<23:16>(v5224)
  t487 = extract<15:8>(v5224)
  t488 = extract<63:56>(v5431)
  t489 = extract<55:48>(v5431)
  t490 = extract<47:40>(v5431)
  t491 = extract<39:32>(v5431)
  t492 = extract<31:24>(v5431)
  t493 = extract<23:16>(v5431)
  t494 = extract<15:8>(v5431)
  t495 = extract<63:56>(v6062)
  t496 = extract<55:48>(v6062)
  t497 = extract<47:40>(v6062)
  t498 = extract<39:32>(v6062)
  t499 = extract<31:24>(v6062)
  t500 = extract<23:16>(v6062)
  t501 = extract<15:8>(v6062)
  t502 = (extract<31:0>(v6009) & 0x1)
  t503 = extract<63:56>(v6109)
  t504 = extract<55:48>(v6109)
  t505 = extract<47:40>(v6109)
  t506 = extract<39:32>(v6109)
  t507 = extract<31:24>(v6108)
  t508 = extract<23:16>(v6108)
  t509 = extract<15:8>(v6108)
  t510 = extract<63:56>(v6131)
  t511 = extract<55:48>(v6131)
  t512 = extract<47:40>(v6131)
  t513 = extract<39:32>(v6131)
  t514 = extract<31:24>(v6131)
  t515 = extract<23:16>(v6131)
  t516 = extract<15:8>(v6131)
  t517 = (v6298 - v6305)
  t518 = (v6372 - v6379)
  t519 = (v6446 - v6453)
  t520 = extract<63:56>(v6573)
  t521 = extract<55:48>(v6573)
  t522 = extract<47:40>(v6573)
  t523 = extract<39:32>(v6573)
  t524 = extract<31:24>(v6573)
  t525 = extract<23:16>(v6573)
  t526 = extract<15:8>(v6573)
  t527 = extract<31:0>(v6389)
  t528 = ((((v6387 == 1) ? 0x1 : 0x0) & ((v6313 == 1) ? 0x1 : 0x0)) & ((v6461 == 1) ? 0x1 : 0x0))
  t529 = zext<?>(v6643)
  t530 = extract<63:56>(v6681)
  t531 = extract<55:48>(v6681)
  t532 = extract<47:40>(v6681)
  t533 = extract<39:32>(v6681)
  t534 = extract<31:24>(v6681)
  t535 = extract<23:16>(v6681)
  t536 = extract<15:8>(v6681)
  t537 = extract<63:56>(v6747)
  t538 = extract<55:48>(v6747)
  t539 = extract<47:40>(v6747)
  t540 = extract<39:32>(v6747)
  t541 = extract<31:24>(v6747)
  t542 = extract<23:16>(v6747)
  t543 = extract<15:8>(v6747)
  t544 = extract<63:56>(v6807)
  t545 = extract<55:48>(v6807)
  t546 = extract<47:40>(v6807)
  t547 = extract<39:32>(v6807)
  t548 = extract<31:24>(v6807)
  t549 = extract<23:16>(v6807)
  t550 = extract<15:8>(v6807)
  t551 = extract<63:56>(v6822)
  t552 = extract<55:48>(v6822)
  t553 = extract<47:40>(v6822)
  t554 = extract<39:32>(v6822)
  t555 = extract<31:24>(v6822)
  t556 = extract<23:16>(v6822)
  t557 = extract<15:8>(v6822)
  t558 = extract<31:0>(v6851)
  t559 = (v6859 & 0x7fffff)
  t560 = extract<31:0>((v6851 + v6872))
  t561 = (v6874 & 0x7fffff)
  t562 = extract<31:0>(v6887)
  t563 = (v6894 & 0x7fffff)
  t564 = (v6864 - v6877)
  t565 = (0xfffe00 + extract<31:0>(v6922))
  t566 = (extract<31:0>(v6887) + v6926)
  t567 = (extract<31:0>(v6962) + 0x1)
  t568 = (v6935 & 0x7fffff)
  t569 = (v6897 - v6978)
  t570 = (v6926 & 0x7fffff)
  t571 = (extract<31:0>(v7017) & extract<31:0>(v6922))
  t572 = (v7019 | extract<31:0>(v7001))
  t573 = (v7027 + v6969)
  t574 = extract<63:56>(v7083)
  t575 = extract<55:48>(v7083)
  t576 = extract<47:40>(v7083)
  t577 = extract<39:32>(v7083)
  t578 = extract<31:24>(v7083)
  t579 = extract<23:16>(v7083)
  t580 = extract<15:8>(v7083)
  t581 = extract<31:0>(v7192)
  t582 = extract<31:0>(v7358)
  t583 = ((((v6387 == 1) ? 0x1 : 0x0) & ((v6461 == 1) ? 0x1 : 0x0)) & ((v6313 == 1) ? 0x1 : 0x0))
  t584 = zext<?>(v9650)
  t585 = extract<63:56>(v9682)
  t586 = extract<55:48>(v9682)
  t587 = extract<47:40>(v9682)
  t588 = extract<39:32>(v9682)
  t589 = extract<31:24>(v9682)
  t590 = extract<23:16>(v9682)
  t591 = extract<15:8>(v9682)
  t592 = extract<63:56>(v9763)
  t593 = extract<55:48>(v9763)
  t594 = extract<47:40>(v9763)
  t595 = extract<39:32>(v9763)
  t596 = extract<31:24>(v9763)
  t597 = extract<23:16>(v9763)
  t598 = extract<15:8>(v9763)
  t599 = extract<63:56>(v9782)
  t600 = extract<55:48>(v9782)
  t601 = extract<47:40>(v9782)
  t602 = extract<39:32>(v9782)
  t603 = extract<31:24>(v9782)
  t604 = extract<23:16>(v9782)
  t605 = extract<15:8>(v9782)
  t606 = extract<63:56>(v9819)
  t607 = extract<55:48>(v9819)
  t608 = extract<47:40>(v9819)
  t609 = extract<39:32>(v9819)
  t610 = extract<31:24>(v9819)
  t611 = extract<23:16>(v9819)
  t612 = extract<15:8>(v9819)
  t613 = extract<63:56>(v9882)
  t614 = extract<55:48>(v9882)
  t615 = extract<47:40>(v9882)
  t616 = extract<39:32>(v9882)
  t617 = extract<31:24>(v9882)
  t618 = extract<23:16>(v9882)
  t619 = extract<15:8>(v9882)
  t620 = extract<31:0>(v9912)
  t621 = (v9920 & 0x400)
  t622 = (v9925 + v9925)
  t623 = extract<31:0>((v9912 + v9923))
  t624 = (v9942 - v9933)
  t625 = (0x1800000 & extract<31:0>(v9967))
  t626 = (v9942 & 0x7fffff)
  t627 = (v9947 & 0x7fffff)
  t628 = extract<31:0>((v10020 + v10011))
  t629 = (0x400 - v9993)
  t630 = (v10001 - v9993)
  t631 = (v10027 + extract<31:0>(v10052))
  t632 = (v10071 - v9974)
  t633 = (v10082 - extract<31:0>(v10069))
  t634 = (0x3 & extract<31:0>(v10127))
  t635 = (v10071 & 0x7fffff)
  t636 = (v10091 & 0x7fffff)
  t637 = (0x400000 - v10144)
  t638 = (extract<31:0>(v10020) + extract<31:0>(v10052))
  t639 = (v10191 & 0x7fffff)
  t640 = (extract<31:0>(v10214) & extract<31:0>(v10052))
  t641 = (v10216 | extract<31:0>(v10189))
  t642 = (v10152 - v10144)
  t643 = (v9974 + extract<31:0>(v10069))
  t644 = -(v10249)
  t645 = (v10258 & 0x7fffff)
  t646 = (extract<31:0>(v10281) & extract<31:0>(v10069))
  t647 = (v10283 | extract<31:0>(v10247))
  t648 = (v10291 + v10134)
  t649 = (extract<31:0>(v10167) + 0x1)
  t650 = (v10308 + v10224)
  t651 = (v10317 - v10299)
  t652 = extract<63:56>(v10373)
  t653 = extract<55:48>(v10373)
  t654 = extract<47:40>(v10373)
  t655 = extract<39:32>(v10373)
  t656 = extract<31:24>(v10373)
  t657 = extract<23:16>(v10373)
  t658 = extract<15:8>(v10373)
  t659 = extract<63:56>(v22196)
  t660 = extract<55:48>(v22196)
  t661 = extract<47:40>(v22196)
  t662 = extract<39:32>(v22196)
  t663 = extract<31:24>(v22196)
  t664 = extract<23:16>(v22196)
  t665 = extract<15:8>(v22196)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1814a847b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181531809: mov rbp, rsp
    rbp = v2770;

    // 0x18153180c: sub rsp, 0x2b0
    rsp = 0x7fff001feb80;

    // 0x181531813: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18153181e: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x181531826: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x181531842: mov r13, r10
    r13 = v2818;

    // 0x181531848: mov rcx, r13
    rcx = v2822;

    // 0x181531872: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1815318af: imul rdx, rcx
    rdx = v2842;

    // 0x1815318b3: mov rsi, rcx
    rsi = v2942;

    // 0x1815318ce: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1815318d7: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1815318e3: mov r8, qword ptr [r12 + 0x78]
    r8 = v2048;

    // 0x1815318ef: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1815318fb: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x18153190a: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x181531925: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x181531952: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x181531998: movdqu xmm0, xmmword ptr [rcx + rax]
    zmm0 = 0x0;

    // 0x1815319aa: mov rcx, r13
    rcx = v2822;

    // 0x1815319bd: imul rdx, rsi
    rdx = v3199;

    // 0x1815319c1: mov r14, rsi
    r14 = v2948;

    // 0x1815319e0: mov r11, r9
    r11 = v2807;

    // 0x1815319ed: mov r9, rdx
    r9 = v3270;

    // 0x181531a17: mov rsi, rdi
    rsi = v2805;

    // 0x181531a1a: mov rbx, rdi
    rbx = v2805;

    // 0x181531a36: mov rdi, rcx
    rdi = v3363;

    // 0x181531a40: mov rsi, rbx
    rsi = v3315;

    // 0x181531a9b: imul r15, r14
    r15 = v3489;

    // 0x181531aa9: imul r10, r8
    r10 = t1;

    // 0x181531aad: mov eax, r10d
    rax = t2;

    // 0x181531ab0: and eax, 0x7ffffc
    rax = t3;

    // 0x181531ab5: mov r8d, eax
    r8 = t3;

    // 0x181531abe: lea ecx, [rsi + r10]
    rcx = t4;

    // 0x181531ac7: and ecx, eax
    rcx = t5;

    // 0x181531ad0: mov r12, rsi
    r12 = v3468;

    // 0x181531ad7: mov r14, r10
    r14 = v3497;

    // 0x181531ada: shr r14, 0x17
    r14 = t6;

    // 0x181531ade: mov ebx, r14d
    rbx = t7;

    // 0x181531ae1: and ebx, eax
    rbx = t8;

    // 0x181531ae8: seta dil
    rdi = t9;

    // 0x181531aec: add r12d, edi
    r12 = t10;

    // 0x181531aef: lea r8d, [r12 + r14]
    r8 = t11;

    // 0x181531af3: mov edx, r8d
    rdx = t11;

    // 0x181531af6: shl r8, 0x17
    r8 = t12;

    // 0x181531afa: or rcx, r8
    rcx = t13;

    // 0x181531afd: and edx, eax
    rdx = t14;

    // 0x181531b03: mov r8, r10
    r8 = v3497;

    // 0x181531b06: shr r8, 0x2e
    r8 = t15;

    // 0x181531b0a: add esi, r8d
    rsi = t16;

    // 0x181531b11: seta al
    rax = t17;

    // 0x181531b1d: sete dl
    rdx = t18;

    // 0x181531b20: and edx, edi
    rdx = t19;

    // 0x181531b22: or edx, eax
    rdx = t20;

    // 0x181531b24: add edx, esi
    rdx = t21;

    // 0x181531b30: and rcx, r12
    rcx = t22;

    // 0x181531b33: mov rax, qword ptr [rbp - 0x60]
    rax = v2805;

    // 0x181531b3d: add r11, rcx
    r11 = t23;

    // 0x181531b40: shl rdx, 0x2e
    rdx = t24;

    // 0x181531b44: add r11, rdx
    r11 = t25;

    // 0x181531b4a: mov rdx, rax
    rdx = v3719;

    // 0x181531b50: mov rdi, qword ptr [rbp - 8]
    rdi = v3270;

    // 0x181531b58: add r9, r11
    r9 = v3770;

    // 0x181531b77: mov r9, qword ptr [rbp - 0x110]
    r9 = v2807;

    // 0x181531b91: imul rcx, qword ptr [rbp - 0xe8]
    rcx = v3828;

    // 0x181531ba9: movdqu xmm1, xmmword ptr [rcx + rax]
    zmm1 = 0x0;

    // 0x181531bc6: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3328;

    // 0x181531bcf: mov rsi, rcx
    rsi = v3892;

    // 0x181531bf1: mov r11, r12
    r11 = v3710;

    // 0x181531c08: mov r12, rdi
    r12 = v3778;

    // 0x181531c0f: add r10d, eax
    r10 = t26;

    // 0x181531c12: and r10d, r13d
    r10 = t27;

    // 0x181531c1a: mov rcx, rax
    rcx = v3987;

    // 0x181531c1d: mov rsi, rax
    rsi = v3987;

    // 0x181531c34: seta al
    rax = t28;

    // 0x181531c37: add ecx, eax
    rcx = t29;

    // 0x181531c39: add r14d, ecx
    r14 = t30;

    // 0x181531c3c: mov edx, r14d
    rdx = t30;

    // 0x181531c3f: shl r14, 0x17
    r14 = t31;

    // 0x181531c43: or r10, r14
    r10 = t32;

    // 0x181531c4a: add esi, r8d
    rsi = t33;

    // 0x181531c4d: and edx, edi
    rdx = t34;

    // 0x181531c53: seta dil
    rdi = t35;

    // 0x181531c5f: sete dl
    rdx = t36;

    // 0x181531c62: and edx, eax
    rdx = t37;

    // 0x181531c64: or edx, edi
    rdx = t38;

    // 0x181531c66: add edx, esi
    rdx = t39;

    // 0x181531c68: shl rdx, 0x2e
    rdx = t40;

    // 0x181531c6c: and r10, r11
    r10 = t41;

    // 0x181531c6f: sub r10, r15
    r10 = t42;

    // 0x181531c72: add r10, rdx
    r10 = t43;

    // 0x181531c80: mov r14, r9
    r14 = v3809;

    // 0x181531cbe: mov rdi, rdx
    rdi = v4265;

    // 0x181531cc7: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3794;

    // 0x181531cd2: mov r9, rbx
    r9 = v4294;

    // 0x181531cd5: mov r8, rsi
    r8 = v4285;

    // 0x181531d1f: mov r15, r9
    r15 = v4313;

    // 0x181531d43: mov r13, r9
    r13 = v4313;

    // 0x181531d53: mov r12, r9
    r12 = v4493;

    // 0x181531e09: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3057;

    // 0x181531e10: mov rdi, r10
    rdi = v4813;

    // 0x181531e13: xor rdi, rsi
    rdi = t44;

    // 0x181531e16: imul rdi, rsi
    rdi = t45;

    // 0x181531e1a: mov rcx, rdi
    rcx = v4824;

    // 0x181531e1d: shr rcx, 0x3c
    rcx = t46;

    // 0x181531e21: mov rax, rdi
    rax = v4824;

    // 0x181531e24: shr rax, 0x20
    rax = t47;

    // 0x181531e28: shr rax, cl
    rax = t48;

    // 0x181531e35: xor rax, rdi
    rax = t49;

    // 0x181531e38: imul rax, rsi
    rax = t50;

    // 0x181531e46: mov rdi, r10
    rdi = v4813;

    // 0x181531e49: xor rdi, rdx
    rdi = t51;

    // 0x181531e4c: imul rdi, rdx
    rdi = t52;

    // 0x181531e50: mov rcx, rdi
    rcx = v4889;

    // 0x181531e53: shr rcx, 0x3c
    rcx = t53;

    // 0x181531e57: mov rsi, rdi
    rsi = v4889;

    // 0x181531e5a: shr rsi, 0x20
    rsi = t54;

    // 0x181531e5e: shr rsi, cl
    rsi = t55;

    // 0x181531e61: xor rsi, rdi
    rsi = t56;

    // 0x181531e64: imul rsi, rdx
    rsi = t57;

    // 0x181531e68: xor rax, rsi
    rax = t58;

    // 0x181531e75: add rdx, rax
    rdx = t59;

    // 0x181531e82: mov r8, r10
    r8 = v4813;

    // 0x181531e85: xor r8, rdi
    r8 = t60;

    // 0x181531e88: imul r8, rdi
    r8 = t61;

    // 0x181531e8c: mov rcx, r8
    rcx = v4957;

    // 0x181531e8f: shr rcx, 0x3c
    rcx = t62;

    // 0x181531e93: mov rax, r8
    rax = v4957;

    // 0x181531e96: shr rax, 0x20
    rax = t63;

    // 0x181531e9a: shr rax, cl
    rax = t64;

    // 0x181531e9d: xor rax, r8
    rax = t65;

    // 0x181531ea0: imul rax, rdi
    rax = t66;

    // 0x181531ea4: xor rax, rsi
    rax = t67;

    // 0x181531eb1: mov r8, r10
    r8 = v4813;

    // 0x181531eb4: xor r8, rdi
    r8 = t68;

    // 0x181531eb7: imul r8, rdi
    r8 = t69;

    // 0x181531ebb: mov rcx, r8
    rcx = v5015;

    // 0x181531ebe: shr rcx, 0x3c
    rcx = t70;

    // 0x181531ec2: mov r9, r8
    r9 = v5015;

    // 0x181531ec5: shr r9, 0x20
    r9 = t71;

    // 0x181531ec9: shr r9, cl
    r9 = t72;

    // 0x181531ed6: xor rcx, rax
    rcx = t73;

    // 0x181531ed9: xor r9, r8
    r9 = t74;

    // 0x181531edc: imul r9, rdi
    r9 = t75;

    // 0x181531ee0: xor r9, rsi
    r9 = t76;

    // 0x181531eed: xor rdi, r9
    rdi = t77;

    // 0x181531ef2: or rdi, rcx
    rdi = t78;

    // 0x181531ef5: sete al
    rax = t79;

    // 0x181531f02: mov r9, r10
    r9 = v4813;

    // 0x181531f05: xor r9, rdi
    r9 = t80;

    // 0x181531f08: imul r9, rdi
    r9 = t81;

    // 0x181531f0c: mov rcx, r9
    rcx = v5107;

    // 0x181531f0f: shr rcx, 0x3c
    rcx = t82;

    // 0x181531f13: mov r8, r9
    r8 = v5107;

    // 0x181531f16: shr r8, 0x20
    r8 = t83;

    // 0x181531f1a: shr r8, cl
    r8 = t84;

    // 0x181531f1d: xor r8, r9
    r8 = t85;

    // 0x181531f20: imul r8, rdi
    r8 = t86;

    // 0x181531f24: xor r8, rsi
    r8 = t87;

    // 0x181531f39: sete cl
    rcx = t88;

    // 0x181531f3c: and ecx, eax
    rcx = t89;

    // 0x181531f3e: mov r8, rcx
    r8 = v5169;

    // 0x181531f4b: mov r10, qword ptr [rbp - 0x88]
    r10 = v3161;

    // 0x181531f52: mov rdi, r10
    rdi = v5180;

    // 0x181531f55: xor rdi, rsi
    rdi = v5178;

    // 0x181531f5c: mov rcx, rdi
    rcx = v5191;

    // 0x181531f63: mov rax, rdi
    rax = v5191;

    // 0x181531f6d: imul r8, rdx
    r8 = t90;

    // 0x181531f71: mov r9, r8
    r9 = v5220;

    // 0x181531f85: mov rsi, r10
    rsi = v5180;

    // 0x181531f88: xor rsi, rdx
    rsi = v5237;

    // 0x181531f8f: mov rcx, rsi
    rcx = v5248;

    // 0x181531f96: mov rdi, rsi
    rdi = v5248;

    // 0x181531fc1: mov rdi, r10
    rdi = v5180;

    // 0x181531fc4: xor rdi, rsi
    rdi = v5304;

    // 0x181531fcb: mov rcx, rdi
    rcx = v5315;

    // 0x181531fd2: mov r8, rdi
    r8 = v5315;

    // 0x181532016: sub r13, r9
    r13 = t91;

    // 0x181532020: add r13, 0x2ed2e
    r13 = t92;

    // 0x181532027: imul r13, rsi
    r13 = v5423;

    // 0x181532042: mov rdi, r10
    rdi = v5180;

    // 0x181532045: xor rdi, rsi
    rdi = v5455;

    // 0x18153204c: mov rcx, rdi
    rcx = v5466;

    // 0x181532053: mov r8, rdi
    r8 = v5466;

    // 0x18153207b: mov rdi, rdx
    rdi = v5537;

    // 0x181532088: mov r8, r10
    r8 = v5180;

    // 0x18153208b: xor r8, rdx
    r8 = v5541;

    // 0x181532092: mov rcx, r8
    rcx = v5552;

    // 0x181532099: mov rsi, r8
    rsi = v5552;

    // 0x1815320b4: add r13, r9
    r13 = t93;

    // 0x1815320b7: mov rax, rsi
    rax = v5592;

    // 0x1815320ba: sub rax, r13
    rax = t94;

    // 0x1815320c7: add r11, rax
    r11 = t95;

    // 0x1815320d4: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3044;

    // 0x1815320db: mov rsi, r10
    rsi = v5640;

    // 0x1815320de: xor rsi, rax
    rsi = t96;

    // 0x1815320e1: imul rsi, rax
    rsi = t97;

    // 0x1815320e5: mov rcx, rsi
    rcx = v5651;

    // 0x1815320e8: shr rcx, 0x3c
    rcx = t98;

    // 0x1815320ec: mov rdx, rsi
    rdx = v5651;

    // 0x1815320ef: shr rdx, 0x20
    rdx = t99;

    // 0x1815320f3: shr rdx, cl
    rdx = t100;

    // 0x1815320f9: mov r9, rdi
    r9 = v5539;

    // 0x181532106: xor rdx, rsi
    rdx = t101;

    // 0x181532109: imul rdx, rax
    rdx = t102;

    // 0x181532117: mov rdi, r10
    rdi = v5640;

    // 0x18153211a: xor rdi, rsi
    rdi = t103;

    // 0x18153211d: imul rdi, rsi
    rdi = t104;

    // 0x181532121: mov rcx, rdi
    rcx = v5724;

    // 0x181532124: shr rcx, 0x3c
    rcx = t105;

    // 0x181532128: mov rax, rdi
    rax = v5724;

    // 0x18153212b: shr rax, 0x20
    rax = t106;

    // 0x18153212f: shr rax, cl
    rax = t107;

    // 0x181532132: xor rax, rdi
    rax = t108;

    // 0x181532135: imul rax, rsi
    rax = t109;

    // 0x181532139: xor rdx, rax
    rdx = t110;

    // 0x181532146: mov rdi, r10
    rdi = v5640;

    // 0x181532149: xor rdi, rsi
    rdi = t111;

    // 0x18153214c: imul rdi, rsi
    rdi = t112;

    // 0x181532150: mov rcx, rdi
    rcx = v5782;

    // 0x181532153: shr rcx, 0x3c
    rcx = t113;

    // 0x181532157: mov r8, rdi
    r8 = v5782;

    // 0x18153215a: shr r8, 0x20
    r8 = t114;

    // 0x18153215e: shr r8, cl
    r8 = t115;

    // 0x18153216b: xor rcx, rdx
    rcx = t116;

    // 0x18153216e: xor r8, rdi
    r8 = t117;

    // 0x181532171: imul r8, rsi
    r8 = t118;

    // 0x181532175: xor r8, rax
    r8 = t119;

    // 0x181532182: xor rdx, r8
    rdx = t120;

    // 0x181532185: or rdx, rcx
    rdx = t121;

    // 0x181532192: mov rdi, r10
    rdi = v5640;

    // 0x181532195: xor rdi, rsi
    rdi = t122;

    // 0x181532198: imul rdi, rsi
    rdi = t123;

    // 0x18153219c: mov rcx, rdi
    rcx = v5865;

    // 0x18153219f: shr rcx, 0x3c
    rcx = t124;

    // 0x1815321a3: mov r8, rdi
    r8 = v5865;

    // 0x1815321a6: shr r8, 0x20
    r8 = t125;

    // 0x1815321aa: shr r8, cl
    r8 = t126;

    // 0x1815321ad: xor r8, rdi
    r8 = t127;

    // 0x1815321b0: imul r8, rsi
    r8 = t128;

    // 0x1815321b4: xor r8, rax
    r8 = t129;

    // 0x1815321c1: xor rcx, r8
    rcx = t130;

    // 0x1815321db: mov r8, qword ptr [rbp - 0x68]
    r8 = v2867;

    // 0x1815321e2: add r13, r11
    r13 = v5610;

    // 0x1815321ef: sub r11, r13
    r11 = t131;

    // 0x1815321fc: imul r11, rsi
    r11 = v5970;

    // 0x181532202: or rcx, rdx
    rcx = t132;

    // 0x181532205: sete sil
    rsi = t133;

    // 0x181532213: mov r9, r10
    r9 = v5640;

    // 0x181532216: xor r9, rdx
    r9 = t134;

    // 0x181532219: imul r9, rdx
    r9 = t135;

    // 0x18153221d: mov rcx, r9
    rcx = v6022;

    // 0x181532220: shr rcx, 0x3c
    rcx = t136;

    // 0x181532224: mov rdi, r9
    rdi = v6022;

    // 0x181532227: shr rdi, 0x20
    rdi = t137;

    // 0x18153222b: shr rdi, cl
    rdi = t138;

    // 0x18153222e: xor rdi, r9
    rdi = t139;

    // 0x181532231: imul rdi, rdx
    rdi = t140;

    // 0x181532235: xor rdi, rax
    rdi = t141;

    // 0x18153223f: mov rax, rdi
    rax = v6062;

    // 0x181532242: sub rax, r13
    rax = t142;

    // 0x181532245: sub rax, r11
    rax = t143;

    // 0x181532252: add r9, rax
    r9 = t144;

    // 0x181532255: and esi, r8d
    rsi = t145;

    // 0x18153225f: imul r9, rsi
    r9 = t146;

    // 0x181532263: lea rax, [r11 + r9]
    rax = t147;

    // 0x18153226e: add rax, r13
    rax = t148;

    // 0x18153227b: sub r10, rax
    r10 = t149;

    // 0x181532288: imul rdi, qword ptr [rbp - 0xb0]
    rdi = t150;

    // 0x18153229a: mov rdx, rdi
    rdx = v6164;

    // 0x18153229d: xor rdx, r15
    rdx = t151;

    // 0x1815322a0: imul rdx, r15
    rdx = t152;

    // 0x1815322a4: mov rcx, rdx
    rcx = v6179;

    // 0x1815322a7: shr rcx, 0x3c
    rcx = t153;

    // 0x1815322ab: mov r14, rdx
    r14 = v6179;

    // 0x1815322ae: shr r14, 0x20
    r14 = t154;

    // 0x1815322b2: shr r14, cl
    r14 = t155;

    // 0x1815322bf: mov rax, rdi
    rax = v6164;

    // 0x1815322c2: xor rax, r8
    rax = t156;

    // 0x1815322c5: imul rax, r8
    rax = t157;

    // 0x1815322c9: mov rcx, rax
    rcx = v6219;

    // 0x1815322cc: shr rcx, 0x3c
    rcx = t158;

    // 0x1815322d0: mov rsi, rax
    rsi = v6219;

    // 0x1815322d3: shr rsi, 0x20
    rsi = t159;

    // 0x1815322d7: shr rsi, cl
    rsi = t160;

    // 0x1815322da: xor r14, rdx
    r14 = t161;

    // 0x1815322dd: imul r14, r15
    r14 = t162;

    // 0x1815322e1: xor rsi, rax
    rsi = t163;

    // 0x1815322e4: imul rsi, r8
    rsi = t164;

    // 0x1815322e8: mov r12, qword ptr [rbp - 8]
    r12 = v3270;

    // 0x181532303: xor r14, rsi
    r14 = t165;

    // 0x181532313: sete r14b
    r14 = t166;

    // 0x181532325: mov rdx, rdi
    rdx = v6164;

    // 0x181532328: xor rdx, rax
    rdx = t167;

    // 0x18153232b: imul rdx, rax
    rdx = t168;

    // 0x18153232f: mov rcx, rdx
    rcx = v6332;

    // 0x181532332: shr rcx, 0x3c
    rcx = t169;

    // 0x181532336: mov r8, rdx
    r8 = v6332;

    // 0x181532339: shr r8, 0x20
    r8 = t170;

    // 0x18153233d: shr r8, cl
    r8 = t171;

    // 0x181532340: xor r8, rdx
    r8 = t172;

    // 0x181532343: imul r8, rax
    r8 = t173;

    // 0x181532347: xor r8, rsi
    r8 = t174;

    // 0x181532357: sete r15b
    r15 = t175;

    // 0x181532369: mov rdx, rdi
    rdx = v6164;

    // 0x18153236c: xor rdx, rax
    rdx = t176;

    // 0x18153236f: imul rdx, rax
    rdx = t177;

    // 0x181532373: mov rcx, rdx
    rcx = v6406;

    // 0x181532376: shr rcx, 0x3c
    rcx = t178;

    // 0x18153237a: mov r8, rdx
    r8 = v6406;

    // 0x18153237d: shr r8, 0x20
    r8 = t179;

    // 0x181532381: shr r8, cl
    r8 = t180;

    // 0x181532384: xor r8, rdx
    r8 = t181;

    // 0x181532387: imul r8, rax
    r8 = t182;

    // 0x18153238b: xor r8, rsi
    r8 = t183;

    // 0x18153239b: sete bl
    rbx = t184;

    // 0x1815323ae: mov rdx, rdi
    rdx = v6164;

    // 0x1815323b1: xor rdx, rax
    rdx = t185;

    // 0x1815323b4: imul rdx, rax
    rdx = t186;

    // 0x1815323b8: mov rcx, rdx
    rcx = v6480;

    // 0x1815323bb: shr rcx, 0x3c
    rcx = t187;

    // 0x1815323bf: mov r8, rdx
    r8 = v6480;

    // 0x1815323c2: shr r8, 0x20
    r8 = t188;

    // 0x1815323c6: shr r8, cl
    r8 = t189;

    // 0x1815323c9: xor r8, rdx
    r8 = t190;

    // 0x1815323cc: imul r8, rax
    r8 = t191;

    // 0x1815323d0: xor r8, rsi
    r8 = t192;

    // 0x1815323d3: sub r8, r13
    r8 = t193;

    // 0x1815323d6: sub r8, r11
    r8 = t194;

    // 0x1815323d9: sub r8, r9
    r8 = t195;

    // 0x1815323dc: sub r8, r10
    r8 = v6543;

    // 0x1815323e9: add rax, r8
    rax = t196;

    // 0x1815323ec: mov rcx, qword ptr [rbp - 0x198]
    rcx = v2792;

    // 0x1815323f3: mov rdx, qword ptr [rbp - 0x188]
    rdx = v5224;

    // 0x1815323fa: add rcx, rdx
    rcx = t197;

    // 0x181532404: mov r13, qword ptr [rbp - 0xf0]
    r13 = v5431;

    // 0x18153240b: add r13, rcx
    r13 = t198;

    // 0x18153240e: add r13, qword ptr [rbp - 0x88]
    r13 = v6594;

    // 0x181532415: add r13, qword ptr [rbp - 0x90]
    r13 = t199;

    // 0x18153241c: add r13, r10
    r13 = v6610;

    // 0x18153241f: mov ecx, r15d
    rcx = t200;

    // 0x181532422: and cl, r14b
    rcx = t201;

    // 0x181532425: and cl, bl
    rcx = t202;

    // 0x181532427: movzx ecx, cl
    rcx = t203;

    // 0x181532431: mov r9, rcx
    r9 = v6647;

    // 0x181532445: add r13, rcx
    r13 = t204;

    // 0x181532448: add r13, rax
    r13 = v6673;

    // 0x18153245c: mov rdx, rdi
    rdx = v6164;

    // 0x18153245f: xor rdx, rax
    rdx = t205;

    // 0x181532462: imul rdx, rax
    rdx = t206;

    // 0x181532466: mov rcx, rdx
    rcx = v6711;

    // 0x181532469: shr rcx, 0x3c
    rcx = t207;

    // 0x18153246d: mov rsi, rdx
    rsi = v6711;

    // 0x181532470: shr rsi, 0x20
    rsi = t208;

    // 0x181532474: shr rsi, cl
    rsi = t209;

    // 0x181532477: xor rsi, rdx
    rsi = t210;

    // 0x18153247a: imul rsi, rax
    rsi = t211;

    // 0x18153248f: xor rdi, rax
    rdi = t212;

    // 0x181532492: imul rdi, rax
    rdi = t213;

    // 0x181532496: mov rcx, rdi
    rcx = v6771;

    // 0x181532499: shr rcx, 0x3c
    rcx = t214;

    // 0x18153249d: mov rdx, rdi
    rdx = v6771;

    // 0x1815324a0: shr rdx, 0x20
    rdx = t215;

    // 0x1815324a4: shr rdx, cl
    rdx = t216;

    // 0x1815324a7: xor rdx, rdi
    rdx = t217;

    // 0x1815324aa: imul rdx, rax
    rdx = t218;

    // 0x1815324b5: xor rdx, rsi
    rdx = t219;

    // 0x1815324c9: xor rcx, rdx
    rcx = t220;

    // 0x1815324d6: add rax, rcx
    rax = t221;

    // 0x1815324d9: mov edx, eax
    rdx = t222;

    // 0x1815324e0: and edx, ecx
    rdx = t223;

    // 0x1815324e2: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2805;

    // 0x1815324e6: lea r13d, [rax + rsi]
    r13 = t224;

    // 0x1815324ea: and r13d, ecx
    r13 = t225;

    // 0x1815324ed: mov rsi, rax
    rsi = v6851;

    // 0x1815324f0: shr rsi, 0x17
    rsi = t226;

    // 0x1815324f4: mov edi, esi
    rdi = t227;

    // 0x1815324f6: and edi, ecx
    rdi = t228;

    // 0x181532502: seta cl
    rcx = t229;

    // 0x181532505: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3328;

    // 0x18153250c: add edx, ecx
    rdx = t230;

    // 0x18153250e: add esi, edx
    rsi = t231;

    // 0x181532510: mov r8, rdx
    r8 = v6927;

    // 0x181532513: mov edx, esi
    rdx = t231;

    // 0x181532515: shl rsi, 0x17
    rsi = t232;

    // 0x181532519: or r13, rsi
    r13 = t233;

    // 0x18153251c: shr rax, 0x2e
    rax = t234;

    // 0x181532520: add eax, dword ptr [rbp - 0xa0]
    rax = t235;

    // 0x181532526: and edx, ebx
    rdx = t236;

    // 0x18153252c: seta sil
    rsi = t237;

    // 0x181532539: sete dl
    rdx = t238;

    // 0x18153253c: and edx, ecx
    rdx = t239;

    // 0x18153253e: or edx, esi
    rdx = t240;

    // 0x181532540: add edx, eax
    rdx = t241;

    // 0x181532542: shl rdx, 0x2e
    rdx = t242;

    // 0x181532550: and r13, rax
    r13 = t243;

    // 0x181532553: or r13, rdx
    r13 = t244;

    // 0x181532556: mov rax, r13
    rax = v7060;

    // 0x181532559: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2880;

    // 0x181532560: sub rax, rcx
    rax = t245;

    // 0x181532567: add rax, rcx
    rax = v7069;

    // 0x181532571: mov r15, qword ptr [rbp - 0x58]
    r15 = v3794;

    // 0x18153257e: mov r14, qword ptr [rbp - 0x168]
    r14 = v3287;

    // 0x1815325b0: seta dil
    rdi = t246;

    // 0x1815325ea: mov r8d, edi
    r8 = t247;

    // 0x1815325ed: sub r8b, dl
    r8 = t248;

    // 0x1815325f4: sete r8b
    r8 = t249;

    // 0x1815325f8: and r8b, dil
    r8 = t248;

    // 0x1815325fb: or r8b, sil
    r8 = t248;

    // 0x18153260e: add r8b, r9b
    r8 = t248;

    // 0x181532611: sub r8b, bl
    r8 = t248;

    // 0x181532618: mov eax, r8d
    rax = t250;

    // 0x18153261b: shl al, 6
    rax = t251;

    // 0x181532630: mov rdi, rax
    rdi = v7394;

    // 0x181532633: xor rdi, rsi
    rdi = v7396;

    // 0x18153263a: mov rcx, rdi
    rcx = v7407;

    // 0x181532641: mov rdx, rdi
    rdx = v7407;

    // 0x18153265c: mov rdi, rax
    rdi = v7394;

    // 0x18153265f: xor rdi, rsi
    rdi = v7447;

    // 0x181532666: mov rcx, rdi
    rcx = v7458;

    // 0x18153266d: mov r8, rdi
    r8 = v7458;

    // 0x181532698: mov r8, rax
    r8 = v7394;

    // 0x18153269b: xor r8, rdi
    r8 = v7514;

    // 0x1815326a2: mov rcx, r8
    rcx = v7525;

    // 0x1815326a9: mov r9, r8
    r9 = v7525;

    // 0x1815326d4: xor rax, r9
    rax = v7581;

    // 0x1815326db: mov rcx, rax
    rcx = v7590;

    // 0x1815326e2: mov r8, rax
    r8 = v7590;

    // 0x1815326ec: or rdi, rsi
    rdi = v7507;

    // 0x181532706: or rax, rdi
    rax = v7619;

    // 0x1815327d1: mov r8, rdx
    r8 = v7975;

    // 0x1815327d4: xor r8, rsi
    r8 = v7977;

    // 0x1815327db: mov rcx, r8
    rcx = v7988;

    // 0x1815327e2: mov rdi, r8
    rdi = v7988;

    // 0x1815327fd: mov r9, rdx
    r9 = v7975;

    // 0x181532800: xor r9, r8
    r9 = v8028;

    // 0x181532807: mov rcx, r9
    rcx = v8039;

    // 0x18153280e: mov rsi, r9
    rsi = v8039;

    // 0x18153282c: mov rbx, rdx
    rbx = v7975;

    // 0x18153282f: xor rbx, r11
    rbx = v8086;

    // 0x181532836: mov rcx, rbx
    rcx = v8097;

    // 0x18153283d: mov r9, rbx
    r9 = v8097;

    // 0x181532868: xor rdx, rdi
    rdx = v8153;

    // 0x18153286f: mov rcx, rdx
    rcx = v8162;

    // 0x181532876: mov r11, rdx
    r11 = v8162;

    // 0x1815328a4: or rdx, r8
    rdx = v8128;

    // 0x1815328a7: or rdx, rcx
    rdx = v8193;

    // 0x181532961: mov rdi, rax
    rdi = v8547;

    // 0x181532964: mov r11, rax
    r11 = v8547;

    // 0x181532967: xor rdi, rdx
    rdi = v8549;

    // 0x18153296e: mov rcx, rdi
    rcx = v8562;

    // 0x181532975: mov rsi, rdi
    rsi = v8562;

    // 0x181532989: mov r9, rax
    r9 = v8547;

    // 0x18153298c: xor r9, r8
    r9 = v8591;

    // 0x181532993: mov rcx, r9
    rcx = v8602;

    // 0x18153299a: mov rax, r9
    rax = v8602;

    // 0x1815329d3: mov rdi, r11
    rdi = v8553;

    // 0x1815329d6: xor rdi, rsi
    rdi = v8669;

    // 0x1815329dd: mov rcx, rdi
    rcx = v8691;

    // 0x1815329e4: mov r8, rdi
    r8 = v8691;

    // 0x181532a0f: mov r8, r11
    r8 = v8553;

    // 0x181532a12: xor r8, rdi
    r8 = v8747;

    // 0x181532a19: mov rcx, r8
    rcx = v8758;

    // 0x181532a20: mov r9, r8
    r9 = v8758;

    // 0x181532a2a: or rsi, rdx
    rsi = v8662;

    // 0x181532a44: or rax, rsi
    rax = v8787;

    // 0x181532b02: mov rax, rcx
    rax = v9144;

    // 0x181532b05: mov r9, rcx
    r9 = v9144;

    // 0x181532b08: xor rax, rsi
    rax = v9146;

    // 0x181532b0f: mov rcx, rax
    rcx = v9159;

    // 0x181532b16: mov rdx, rax
    rdx = v9159;

    // 0x181532b2d: mov r8, r9
    r8 = v9150;

    // 0x181532b30: xor r8, rdi
    r8 = v9195;

    // 0x181532b37: mov rcx, r8
    rcx = v9206;

    // 0x181532b3e: mov rax, r8
    rax = v9206;

    // 0x181532b60: mov rdi, r9
    rdi = v9150;

    // 0x181532b6a: xor rdi, rsi
    rdi = v9257;

    // 0x181532b71: mov rcx, rdi
    rcx = v9279;

    // 0x181532b78: mov r8, rdi
    r8 = v9279;

    // 0x181532ba6: or rdx, rcx
    rdx = v9310;

    // 0x181532bb3: mov rdi, r9
    rdi = v9150;

    // 0x181532bb6: xor rdi, rsi
    rdi = v9351;

    // 0x181532bbd: mov rcx, rdi
    rcx = v9362;

    // 0x181532bc4: mov r8, rdi
    r8 = v9362;

    // 0x181532be5: or rax, rdx
    rax = v9344;

    // 0x181532c18: mov r9, qword ptr [rbp - 0x110]
    r9 = v2807;

    // 0x181532c4b: mov rax, r8
    rax = v9527;

    // 0x181532c51: mov rcx, rax
    rcx = v9538;

    // 0x181532c7f: mov rdx, r9
    rdx = v9479;

    // 0x181532c82: mov r9, qword ptr [rbp - 0x68]
    r9 = v2867;

    // 0x181532c89: or r9, rax
    r9 = v9604;

    // 0x181532c8c: mov r10, qword ptr [rbp - 8]
    r10 = v3270;

    // 0x181532c93: or rdx, r9
    rdx = v9611;

    // 0x181532c96: mov al, byte ptr [rbp - 0x38]
    rax = t252;

    // 0x181532c99: and al, byte ptr [rbp - 0x98]
    rax = t253;

    // 0x181532c9f: and al, byte ptr [rbp - 0x40]
    rax = t254;

    // 0x181532ca2: movzx eax, al
    rax = t255;

    // 0x181532ca8: or rdx, qword ptr [rbp - 0xf8]
    rdx = t256;

    // 0x181532caf: or rdx, qword ptr [rbp - 0xc0]
    rdx = v9661;

    // 0x181532cb6: or rdx, rax
    rdx = v9668;

    // 0x181532cb9: mov r10, rdx
    r10 = v9675;

    // 0x181532cd8: mov rax, r8
    rax = v9527;

    // 0x181532ce4: add rax, qword ptr [rbp - 0x28]
    rax = v9698;

    // 0x181532ce8: adc rsi, qword ptr [rbp - 0x20]
    rsi = v9711;

    // 0x181532cf3: imul rsi, r10
    rsi = t257;

    // 0x181532cf7: mul r10
    rax = t258;
    rdx = t259;

    // 0x181532cfa: add rdx, rsi
    rdx = t260;

    // 0x181532cfd: add rax, rcx
    rax = t261;

    // 0x181532d07: adc rdx, rdi
    rdx = t262;

    // 0x181532d11: mov rax, qword ptr [rbp - 0xe8]
    rax = v3987;

    // 0x181532d18: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2992;

    // 0x181532d1c: sub rax, rcx
    rax = t263;

    // 0x181532d1f: mov r15, qword ptr [rbp - 0x88]
    r15 = v6647;

    // 0x181532d2a: add rax, rcx
    rax = v9803;

    // 0x181532d3e: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6281;

    // 0x181532d49: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3018;

    // 0x181532d50: add rax, rsi
    rax = v9846;

    // 0x181532d61: sub rdx, rsi
    rdx = t264;

    // 0x181532d64: add rdx, r13
    rdx = t265;

    // 0x181532d6b: add rdx, rax
    rdx = v9848;

    // 0x181532d7f: xor rax, qword ptr [rbp - 0x178]
    rax = t266;

    // 0x181532d90: add rcx, rax
    rcx = t267;

    // 0x181532d93: mov eax, ecx
    rax = t268;

    // 0x181532d95: mov r13, qword ptr [rbp - 0x78]
    r13 = v3070;

    // 0x181532d99: and eax, r13d
    rax = t269;

    // 0x181532d9c: add eax, eax
    rax = t270;

    // 0x181532d9e: lea r12d, [rcx + r13]
    r12 = t271;

    // 0x181532da2: mov esi, r12d
    rsi = t271;

    // 0x181532da5: sub r12d, eax
    r12 = t272;

    // 0x181532da8: mov rax, r13
    rax = v9923;

    // 0x181532daf: mov rdx, rcx
    rdx = v9912;

    // 0x181532db2: shr rdx, 0x16
    rdx = t273;

    // 0x181532db6: and eax, edx
    rax = t274;

    // 0x181532dc2: and esi, edi
    rsi = t275;

    // 0x181532dc4: and r12d, edi
    r12 = t276;

    // 0x181532dc7: mov r10, r13
    r10 = v9923;

    // 0x181532dce: mov r8, rcx
    r8 = v9912;

    // 0x181532dd1: shr r8, 0x17
    r8 = t277;

    // 0x181532dd5: lea r9d, [r8 + r10]
    r9 = t278;

    // 0x181532de0: seta dil
    rdi = t279;

    // 0x181532de9: seta dl
    rdx = t280;

    // 0x181532dec: add r9d, edi
    r9 = t281;

    // 0x181532def: mov ebx, r9d
    rbx = t281;

    // 0x181532df2: sub r9d, eax
    r9 = t282;

    // 0x181532df5: sub r9d, edx
    r9 = t283;

    // 0x181532df8: mov r11d, r9d
    r11 = t283;

    // 0x181532dfb: shl r9, 0x17
    r9 = t284;

    // 0x181532dff: or r12, r9
    r12 = t285;

    // 0x181532e02: mov r9, r13
    r9 = v9923;

    // 0x181532e09: mov rsi, rcx
    rsi = v9912;

    // 0x181532e0c: shr rcx, 0x2d
    rcx = t286;

    // 0x181532e10: and r13d, ecx
    r13 = t287;

    // 0x181532e18: and ebx, ecx
    rbx = t288;

    // 0x181532e1a: and r11d, ecx
    r11 = t289;

    // 0x181532e21: shr rsi, 0x2e
    rsi = t290;

    // 0x181532e2b: seta r14b
    r14 = t291;

    // 0x181532e2f: add r8d, edi
    r8 = t292;

    // 0x181532e3b: sete cl
    rcx = t293;

    // 0x181532e3e: and ecx, edi
    rcx = t294;

    // 0x181532e40: or ecx, r14d
    rcx = t295;

    // 0x181532e48: seta dil
    rdi = t296;

    // 0x181532e4c: add eax, edx
    rax = t297;

    // 0x181532e4e: neg eax
    rax = t298;

    // 0x181532e57: sete bl
    rbx = t299;

    // 0x181532e5a: and ebx, edx
    rbx = t300;

    // 0x181532e5c: or ebx, edi
    rbx = t301;

    // 0x181532e5e: add ebx, r13d
    rbx = t302;

    // 0x181532e61: add esi, r9d
    rsi = t303;

    // 0x181532e64: add esi, ecx
    rsi = t304;

    // 0x181532e66: sub esi, ebx
    rsi = t305;

    // 0x181532e72: and r12, rax
    r12 = t306;

    // 0x181532e75: shl rsi, 0x2e
    rsi = t307;

    // 0x181532e79: mov rax, qword ptr [rbp - 0x80]
    rax = v3031;

    // 0x181532e7d: sub r12, rax
    r12 = t308;

    // 0x181532e80: add r12, rsi
    r12 = t309;

    // 0x181532e87: add r12, rax
    r12 = v10351;

    // 0x181532e91: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x181532e96: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x181532ea0: mov rsi, rax
    rsi = v10396;

    // 0x181532ea3: mov r10, rax
    r10 = v10396;

    // 0x181532eaf: mov rdi, r15
    rdi = v10409;

    // 0x181532ec4: mov rcx, r15
    rcx = v10409;

    // 0x181532ef8: mov rsi, r10
    rsi = v10400;

    // 0x181532eff: mov r9, r15
    r9 = v10409;

    // 0x181532f44: mov rdi, rax
    rdi = v10670;

    // 0x181532f47: xor rdi, rsi
    rdi = v10672;

    // 0x181532f4e: mov rcx, rdi
    rcx = v10683;

    // 0x181532f55: mov rdx, rdi
    rdx = v10683;

    // 0x181532f70: mov rdi, rax
    rdi = v10670;

    // 0x181532f73: xor rdi, rsi
    rdi = v10723;

    // 0x181532f7a: mov rcx, rdi
    rcx = v10734;

    // 0x181532f81: mov r8, rdi
    r8 = v10734;

    // 0x181532fac: mov r8, rax
    r8 = v10670;

    // 0x181532faf: xor r8, rdi
    r8 = v10790;

    // 0x181532fb6: mov rcx, r8
    rcx = v10801;

    // 0x181532fbd: mov r9, r8
    r9 = v10801;

    // 0x181532fe8: xor rax, r8
    rax = v10857;

    // 0x181532fef: mov rcx, rax
    rcx = v10866;

    // 0x181532ff6: mov r9, rax
    r9 = v10866;

    // 0x181533000: or rdi, rsi
    rdi = v10783;

    // 0x18153301c: or rax, rdi
    rax = v10895;

    // 0x181533029: mov rsi, r15
    rsi = v10409;

    // 0x181533030: mov rax, r10
    rax = v10400;

    // 0x18153303e: mov rdx, r15
    rdx = v10409;

    // 0x181533045: mov rcx, r10
    rcx = v10400;

    // 0x181533072: mov rsi, r15
    rsi = v10409;

    // 0x181533079: mov r9, r10
    r9 = v10400;

    // 0x1815330c6: mov rdi, rax
    rdi = v11234;

    // 0x1815330c9: xor rdi, rsi
    rdi = v11236;

    // 0x1815330d0: mov rcx, rdi
    rcx = v11247;

    // 0x1815330d7: mov rdx, rdi
    rdx = v11247;

    // 0x1815330f2: mov rdi, rax
    rdi = v11234;

    // 0x1815330f5: xor rdi, rsi
    rdi = v11287;

    // 0x1815330fc: mov rcx, rdi
    rcx = v11298;

    // 0x181533103: mov r8, rdi
    r8 = v11298;

    // 0x18153312e: mov r8, rax
    r8 = v11234;

    // 0x181533131: xor r8, rdi
    r8 = v11354;

    // 0x181533138: mov rcx, r8
    rcx = v11365;

    // 0x18153313f: mov r9, r8
    r9 = v11365;

    // 0x18153316a: xor rax, r8
    rax = v11421;

    // 0x181533171: mov rcx, rax
    rcx = v11430;

    // 0x181533178: mov r9, rax
    r9 = v11430;

    // 0x181533182: or rdi, rsi
    rdi = v11347;

    // 0x18153319e: or rax, rdi
    rax = v11459;

    // 0x1815331cf: mov r11, rdx
    r11 = v11558;

    // 0x1815331e3: mov rcx, r15
    rcx = v10409;

    // 0x1815331ee: mov r8, r13
    r8 = v11536;

    // 0x1815331f5: mov r12, r10
    r12 = v10400;

    // 0x181533200: mov rcx, r11
    rcx = v11562;

    // 0x181533241: mov r9, r13
    r9 = v11536;

    // 0x181533251: mov r10, r11
    r10 = v11562;

    // 0x1815332a3: mov rdx, rsi
    rdx = v11926;

    // 0x1815332a6: xor rdx, rax
    rdx = v11928;

    // 0x1815332ad: mov rcx, rdx
    rcx = v11939;

    // 0x1815332b4: mov r8, rdx
    r8 = v11939;

    // 0x1815332cf: mov r9, rsi
    r9 = v11926;

    // 0x1815332d2: xor r9, rax
    r9 = v11979;

    // 0x1815332d9: mov rcx, r9
    rcx = v11990;

    // 0x1815332e0: mov rdx, r9
    rdx = v11990;

    // 0x1815332fe: mov r10, rsi
    r10 = v11926;

    // 0x181533301: xor r10, r9
    r10 = v12037;

    // 0x181533308: mov rcx, r10
    rcx = v12048;

    // 0x18153330f: mov rax, r10
    rax = v12048;

    // 0x18153333a: xor rsi, rdx
    rsi = v12104;

    // 0x181533341: mov rcx, rsi
    rcx = v12113;

    // 0x181533348: mov r9, rsi
    r9 = v12113;

    // 0x18153335f: or rcx, rbx
    rcx = v12079;

    // 0x18153337b: or rax, rcx
    rax = v12151;

    // 0x181533393: mov r8, qword ptr [rbp - 8]
    r8 = v10400;

    // 0x1815333a0: mov r9, r11
    r9 = v11562;

    // 0x18153346e: mov rbx, rsi
    rbx = v12616;

    // 0x181533471: xor rbx, rdx
    rbx = v12618;

    // 0x181533478: mov rcx, rbx
    rcx = v12629;

    // 0x18153347f: mov rax, rbx
    rax = v12629;

    // 0x181533493: mov r8, rsi
    r8 = v12616;

    // 0x181533496: xor r8, rdi
    r8 = v12658;

    // 0x18153349d: mov rcx, r8
    rcx = v12669;

    // 0x1815334a4: mov r10, r8
    r10 = v12669;

    // 0x1815334d6: mov rdi, rsi
    rdi = v12616;

    // 0x1815334d9: xor rdi, rax
    rdi = v12736;

    // 0x1815334e0: mov rcx, rdi
    rcx = v12747;

    // 0x1815334e7: mov r8, rdi
    r8 = v12747;

    // 0x181533508: or rax, rdx
    rax = v12729;

    // 0x181533515: xor rsi, rdx
    rsi = v12810;

    // 0x18153351c: mov rcx, rsi
    rcx = v12819;

    // 0x181533523: mov rdi, rsi
    rdi = v12819;

    // 0x181533546: or rcx, rax
    rcx = v12803;

    // 0x18153356f: mov rsi, qword ptr [rbp - 0x78]
    rsi = v11605;

    // 0x1815335d3: mov rdi, rax
    rdi = v13128;

    // 0x1815335d6: xor rdi, rdx
    rdi = v13130;

    // 0x1815335dd: mov rcx, rdi
    rcx = v13141;

    // 0x1815335e4: mov rsi, rdi
    rsi = v13141;

    // 0x1815335fb: mov r8, rax
    r8 = v13128;

    // 0x1815335fe: xor r8, rdi
    r8 = v13177;

    // 0x181533605: mov rcx, r8
    rcx = v13188;

    // 0x18153360c: mov r10, r8
    r10 = v13188;

    // 0x181533641: mov rdi, rax
    rdi = v13128;

    // 0x181533644: xor rdi, rdx
    rdi = v13255;

    // 0x18153364b: mov rcx, rdi
    rcx = v13266;

    // 0x181533652: mov r8, rdi
    r8 = v13266;

    // 0x181533685: xor rax, rdx
    rax = v13329;

    // 0x18153368c: mov rcx, rax
    rcx = v13338;

    // 0x181533693: mov rdi, rax
    rdi = v13338;

    // 0x1815336cf: mov r14, r13
    r14 = v11536;

    // 0x1815336d8: mov r12, qword ptr [rbp - 0x20]
    r12 = v10409;

    // 0x1815336eb: mov rcx, qword ptr [rbp - 8]
    rcx = v10400;

    // 0x1815336f8: mov r15, r9
    r15 = v12251;

    // 0x18153377c: mov rsi, rax
    rsi = v13730;

    // 0x18153377f: mov r11, rax
    r11 = v13730;

    // 0x181533782: xor rsi, rdx
    rsi = v13732;

    // 0x181533789: mov rcx, rsi
    rcx = v13745;

    // 0x181533790: mov rax, rsi
    rax = v13745;

    // 0x1815337a4: mov r8, r11
    r8 = v13736;

    // 0x1815337a7: xor r8, rdi
    r8 = v13774;

    // 0x1815337ae: mov rcx, r8
    rcx = v13785;

    // 0x1815337b5: mov r10, r8
    r10 = v13785;

    // 0x1815337ee: mov rdi, r11
    rdi = v13736;

    // 0x1815337f1: xor rdi, rsi
    rdi = v13852;

    // 0x1815337f8: mov rcx, rdi
    rcx = v13874;

    // 0x1815337ff: mov r8, rdi
    r8 = v13874;

    // 0x18153382a: mov r8, r11
    r8 = v13736;

    // 0x18153382d: xor r8, rdi
    r8 = v13930;

    // 0x181533834: mov rcx, r8
    rcx = v13941;

    // 0x18153383b: mov r10, r8
    r10 = v13941;

    // 0x181533845: or rsi, rdx
    rsi = v13845;

    // 0x18153385f: or rax, rsi
    rax = v13970;

    // 0x181533869: mov r10, r9
    r10 = v12251;

    // 0x181533870: mov rax, r13
    rax = v11536;

    // 0x18153387e: mov rdx, r9
    rdx = v12251;

    // 0x181533885: mov rcx, r13
    rcx = v11536;

    // 0x1815338b9: mov r10, r9
    r10 = v12251;

    // 0x1815338c0: mov r11, r13
    r11 = v11536;

    // 0x18153390b: mov rsi, rax
    rsi = v14302;

    // 0x18153390e: xor rsi, rdi
    rsi = v14304;

    // 0x181533915: mov rcx, rsi
    rcx = v14315;

    // 0x18153391c: mov rdx, rsi
    rdx = v14315;

    // 0x181533933: mov r10, rax
    r10 = v14302;

    // 0x181533936: xor r10, r8
    r10 = v14351;

    // 0x18153393d: mov rcx, r10
    rcx = v14362;

    // 0x181533944: mov rsi, r10
    rsi = v14362;

    // 0x18153394b: shr rsi, cl
    rsi = v14377;

    // 0x181533966: mov r8, rax
    r8 = v14302;

    // 0x181533969: xor r8, rdi
    r8 = v14413;

    // 0x181533970: mov rcx, r8
    rcx = v14424;

    // 0x181533977: mov r10, r8
    r10 = v14424;

    // 0x1815339a5: or rdx, rcx
    rdx = v14455;

    // 0x1815339b2: xor rax, rdi
    rax = v14496;

    // 0x1815339b9: mov rcx, rax
    rcx = v14505;

    // 0x1815339c0: mov r8, rax
    r8 = v14505;

    // 0x1815339e3: or rax, rdx
    rax = v14489;

    // 0x181533a74: mov rdi, rax
    rdi = v14826;

    // 0x181533a77: xor rdi, rdx
    rdi = v14828;

    // 0x181533a7e: mov rcx, rdi
    rcx = v14839;

    // 0x181533a85: mov rsi, rdi
    rsi = v14839;

    // 0x181533a9c: mov r8, rax
    r8 = v14826;

    // 0x181533a9f: xor r8, rdi
    r8 = v14875;

    // 0x181533aa6: mov rcx, r8
    rcx = v14886;

    // 0x181533aad: mov r9, r8
    r9 = v14886;

    // 0x181533ae2: mov rdi, rax
    rdi = v14826;

    // 0x181533ae5: xor rdi, rdx
    rdi = v14953;

    // 0x181533aec: mov rcx, rdi
    rcx = v14964;

    // 0x181533af3: mov r8, rdi
    r8 = v14964;

    // 0x181533b26: xor rax, rdx
    rax = v15027;

    // 0x181533b2d: mov rcx, rax
    rcx = v15036;

    // 0x181533b34: mov rdi, rax
    rdi = v15036;

    // 0x181533b6b: mov rdi, r12
    rdi = v13457;

    // 0x181533b72: mov rbx, qword ptr [rbp - 8]
    rbx = v10400;

    // 0x181533b76: mov rax, rbx
    rax = v15135;

    // 0x181533b84: mov rdx, r12
    rdx = v13457;

    // 0x181533b8b: mov rcx, rbx
    rcx = v15135;

    // 0x181533bba: mov rdi, r12
    rdi = v13457;

    // 0x181533bc1: mov r10, rbx
    r10 = v15135;

    // 0x181533c0f: mov rsi, rax
    rsi = v15406;

    // 0x181533c12: xor rsi, rdx
    rsi = v15408;

    // 0x181533c19: mov rcx, rsi
    rcx = v15419;

    // 0x181533c20: mov rdi, rsi
    rdi = v15419;

    // 0x181533c3b: mov r8, rax
    r8 = v15406;

    // 0x181533c3e: xor r8, rdx
    r8 = v15459;

    // 0x181533c45: mov rcx, r8
    rcx = v15470;

    // 0x181533c4c: mov rsi, r8
    rsi = v15470;

    // 0x181533c77: mov r8, rax
    r8 = v15406;

    // 0x181533c7a: xor r8, rdi
    r8 = v15526;

    // 0x181533c81: mov rcx, r8
    rcx = v15537;

    // 0x181533c88: mov r9, r8
    r9 = v15537;

    // 0x181533cb3: xor rax, r8
    rax = v15593;

    // 0x181533cba: mov rcx, rax
    rcx = v15602;

    // 0x181533cc1: mov r9, rax
    r9 = v15602;

    // 0x181533ccb: or rdi, rdx
    rdi = v15519;

    // 0x181533ce8: or rax, rdi
    rax = v15631;

    // 0x181533cf3: mov r8, r15
    r8 = v13502;

    // 0x181533cfa: mov r12, r14
    r12 = v13445;

    // 0x181533cfd: mov rax, r14
    rax = v13445;

    // 0x181533d0b: mov rsi, r15
    rsi = v13502;

    // 0x181533d12: mov rcx, r14
    rcx = v13445;

    // 0x181533d44: mov rdi, r15
    rdi = v13502;

    // 0x181533d4b: mov r8, r14
    r8 = v13445;

    // 0x181533d98: mov r8, rax
    r8 = v15972;

    // 0x181533d9b: xor r8, rdi
    r8 = v15974;

    // 0x181533da2: mov rcx, r8
    rcx = v15985;

    // 0x181533da9: mov rdx, r8
    rdx = v15985;

    // 0x181533dbd: mov r10, rax
    r10 = v15972;

    // 0x181533dc0: xor r10, r9
    r10 = v16014;

    // 0x181533dc7: mov rcx, r10
    rcx = v16025;

    // 0x181533dce: mov rsi, r10
    rsi = v16025;

    // 0x181533e00: mov r8, rax
    r8 = v15972;

    // 0x181533e03: xor r8, rdx
    r8 = v16092;

    // 0x181533e0a: mov rcx, r8
    rcx = v16103;

    // 0x181533e11: mov r9, r8
    r9 = v16103;

    // 0x181533e32: or rdx, rdi
    rdx = v16085;

    // 0x181533e3f: xor rax, rdi
    rax = v16166;

    // 0x181533e46: mov rcx, rax
    rcx = v16175;

    // 0x181533e4d: mov r8, rax
    r8 = v16175;

    // 0x181533e70: or rax, rdx
    rax = v16159;

    // 0x181533e7a: mov rax, qword ptr [rbp - 0x60]
    rax = v14011;

    // 0x181533e89: mov rcx, qword ptr [rbp - 0x78]
    rcx = v14575;

    // 0x181533e99: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v10943;

    // 0x181533ea0: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v11507;

    // 0x181533eb0: mov rcx, qword ptr [rbp - 0x108]
    rcx = v13410;

    // 0x181533ec5: mov rcx, r14
    rcx = v13445;

    // 0x181533ecc: mov r13, qword ptr [rbp - 0x20]
    r13 = v10409;

    // 0x181533ed8: mov rdx, r15
    rdx = v13502;

    // 0x181533ee6: mov r8, r14
    r8 = v13445;

    // 0x181533ef3: mov rdi, r15
    rdi = v13502;

    // 0x181533ef6: mov r11, r15
    r11 = v13502;

    // 0x181533f3a: mov r8, r14
    r8 = v13445;

    // 0x181533f88: mov r8, rax
    r8 = v16692;

    // 0x181533f8b: xor r8, rdi
    r8 = v16694;

    // 0x181533f92: mov rcx, r8
    rcx = v16705;

    // 0x181533f99: mov rdx, r8
    rdx = v16705;

    // 0x181533fad: mov r10, rax
    r10 = v16692;

    // 0x181533fb0: xor r10, r9
    r10 = v16734;

    // 0x181533fb7: mov rcx, r10
    rcx = v16745;

    // 0x181533fbe: mov rsi, r10
    rsi = v16745;

    // 0x181533ff0: mov r8, rax
    r8 = v16692;

    // 0x181533ff3: xor r8, rdx
    r8 = v16812;

    // 0x181533ffa: mov rcx, r8
    rcx = v16823;

    // 0x181534001: mov r9, r8
    r9 = v16823;

    // 0x181534022: or rdx, rdi
    rdx = v16805;

    // 0x18153402f: xor rax, rdi
    rax = v16886;

    // 0x181534036: mov rcx, rax
    rcx = v16895;

    // 0x18153403d: mov r8, rax
    r8 = v16895;

    // 0x181534060: or rax, rdx
    rax = v16879;

    // 0x181534076: mov r14, rbx
    r14 = v15135;

    // 0x181534115: mov rdi, rax
    rdi = v17254;

    // 0x181534118: xor rdi, rdx
    rdi = v17256;

    // 0x18153411f: mov rcx, rdi
    rcx = v17267;

    // 0x181534126: mov rsi, rdi
    rsi = v17267;

    // 0x18153413a: mov r9, rax
    r9 = v17254;

    // 0x18153413d: xor r9, r8
    r9 = v17296;

    // 0x181534144: mov rcx, r9
    rcx = v17307;

    // 0x18153414b: mov r10, r9
    r10 = v17307;

    // 0x18153417d: mov r8, rax
    r8 = v17254;

    // 0x181534180: xor r8, rdx
    r8 = v17374;

    // 0x181534187: mov rcx, r8
    rcx = v17385;

    // 0x18153418e: mov r9, r8
    r9 = v17385;

    // 0x181534195: shr r9, cl
    r9 = v17400;

    // 0x1815341af: or rdx, rdi
    rdx = v17367;

    // 0x1815341bc: xor rax, rdi
    rax = v17448;

    // 0x1815341c3: mov rcx, rax
    rcx = v17457;

    // 0x1815341ca: mov r8, rax
    r8 = v17457;

    // 0x1815341ed: or rax, rdx
    rax = v17441;

    // 0x1815341f7: mov r10, r13
    r10 = v16382;

    // 0x1815341fa: mov r15, r13
    r15 = v16382;

    // 0x181534201: mov r11, r12
    r11 = v15701;

    // 0x181534204: mov rcx, r12
    rcx = v15701;

    // 0x181534211: mov rax, rbx
    rax = v15135;

    // 0x18153421f: mov r9, qword ptr [rbp - 0x28]
    r9 = v13502;

    // 0x181534223: mov rdi, r9
    rdi = v17591;

    // 0x181534230: mov r8, r13
    r8 = v16382;

    // 0x181534237: mov rax, r12
    rax = v15701;

    // 0x18153424c: mov rdx, rbx
    rdx = v15135;

    // 0x18153425a: mov rdx, r9
    rdx = v17591;

    // 0x181534293: mov rsi, r11
    rsi = v17551;

    // 0x18153429e: mov r11, qword ptr [rbp - 0x28]
    r11 = v13502;

    // 0x1815342a2: mov rcx, r11
    rcx = v17802;

    // 0x1815342ea: mov rsi, r13
    rsi = v17916;

    // 0x1815342ed: xor rsi, rax
    rsi = v17918;

    // 0x1815342f4: mov rcx, rsi
    rcx = v17929;

    // 0x1815342fb: mov rdx, rsi
    rdx = v17929;

    // 0x181534316: mov rdi, r13
    rdi = v17916;

    // 0x181534319: xor rdi, rsi
    rdi = v17969;

    // 0x181534320: mov rcx, rdi
    rcx = v17980;

    // 0x181534327: mov rax, rdi
    rax = v17980;

    // 0x181534345: mov r9, r13
    r9 = v17916;

    // 0x181534348: xor r9, rsi
    r9 = v18027;

    // 0x18153434f: mov rcx, r9
    rcx = v18038;

    // 0x181534356: mov rdi, r9
    rdi = v18038;

    // 0x181534388: xor r13, rdx
    r13 = v18105;

    // 0x18153438f: mov rcx, r13
    rcx = v18114;

    // 0x181534396: mov rsi, r13
    rsi = v18114;

    // 0x1815343cd: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v17573;

    // 0x1815343d9: mov rdx, rcx
    rdx = v18209;

    // 0x1815343f2: mov rsi, qword ptr [rbp - 0x100]
    rsi = v17658;

    // 0x181534401: mov rdi, rsi
    rdi = v18256;

    // 0x18153445b: mov rax, rsi
    rax = v18418;

    // 0x18153445e: xor rax, rdi
    rax = v18420;

    // 0x181534465: mov rcx, rax
    rcx = v18431;

    // 0x18153446c: mov rdx, rax
    rdx = v18431;

    // 0x181534483: mov r9, rsi
    r9 = v18418;

    // 0x181534486: xor r9, r8
    r9 = v18467;

    // 0x18153448d: mov rcx, r9
    rcx = v18478;

    // 0x181534494: mov rax, r9
    rax = v18478;

    // 0x1815344c9: mov rdi, rsi
    rdi = v18418;

    // 0x1815344cc: xor rdi, rdx
    rdi = v18545;

    // 0x1815344d3: mov rcx, rdi
    rcx = v18556;

    // 0x1815344da: mov r8, rdi
    r8 = v18556;

    // 0x18153450d: xor rsi, rdx
    rsi = v18619;

    // 0x181534514: mov rcx, rsi
    rcx = v18628;

    // 0x18153451b: mov rdi, rsi
    rdi = v18628;

    // 0x181534558: mov r10, qword ptr [rbp - 0x98]
    r10 = v15701;

    // 0x1815345d5: mov rax, r11
    rax = v18873;

    // 0x1815345f2: mov rsi, rcx
    rsi = v18992;

    // 0x1815345f5: mov r8, rcx
    r8 = v18992;

    // 0x1815345f8: xor rsi, rax
    rsi = v18994;

    // 0x1815345ff: mov rcx, rsi
    rcx = v19007;

    // 0x181534606: mov rdx, rsi
    rdx = v19007;

    // 0x181534621: mov rdi, r8
    rdi = v18998;

    // 0x181534624: xor rdi, rsi
    rdi = v19047;

    // 0x18153462b: mov rcx, rdi
    rcx = v19058;

    // 0x181534632: mov rax, rdi
    rax = v19058;

    // 0x181534650: mov rdi, r8
    rdi = v18998;

    // 0x181534653: mov r9, r8
    r9 = v18998;

    // 0x18153465d: xor rdi, rsi
    rdi = v19105;

    // 0x181534664: mov rcx, rdi
    rcx = v19129;

    // 0x18153466b: mov r8, rdi
    r8 = v19129;

    // 0x181534699: or rax, rcx
    rax = v19160;

    // 0x1815346a6: mov rdi, r9
    rdi = v19109;

    // 0x1815346a9: xor rdi, rsi
    rdi = v19201;

    // 0x1815346b0: mov rcx, rdi
    rcx = v19212;

    // 0x1815346b7: mov r8, rdi
    r8 = v19212;

    // 0x1815346be: shr r8, cl
    r8 = v19227;

    // 0x1815346db: or rcx, rax
    rcx = v19194;

    // 0x1815346e2: mov r9, qword ptr [rbp - 8]
    r9 = v10400;

    // 0x1815346ec: mov r10, qword ptr [rbp - 0x20]
    r10 = v10409;

    // 0x181534761: mov rax, r9
    rax = v19415;

    // 0x181534781: mov rdi, rdx
    rdi = v19534;

    // 0x181534784: xor rdi, rax
    rdi = v19536;

    // 0x18153478b: mov rcx, rdi
    rcx = v19547;

    // 0x181534792: mov rsi, rdi
    rsi = v19547;

    // 0x1815347a6: mov r9, rdx
    r9 = v19534;

    // 0x1815347a9: xor r9, r8
    r9 = v19576;

    // 0x1815347b0: mov rcx, r9
    rcx = v19587;

    // 0x1815347b7: mov r10, r9
    r10 = v19587;

    // 0x1815347e9: mov r8, rdx
    r8 = v19534;

    // 0x1815347ec: xor r8, rax
    r8 = v19654;

    // 0x1815347f3: mov rcx, r8
    rcx = v19665;

    // 0x1815347fa: mov r9, r8
    r9 = v19665;

    // 0x18153481b: or rax, rdi
    rax = v19647;

    // 0x181534828: xor rdx, rdi
    rdx = v19728;

    // 0x18153482f: mov rcx, rdx
    rcx = v19737;

    // 0x181534836: mov r8, rdx
    r8 = v19737;

    // 0x181534859: or rcx, rax
    rcx = v19721;

    // 0x18153485f: mov r11, rdx
    r11 = v19807;

    // 0x181534866: mov rax, qword ptr [rbp - 0x108]
    rax = v13410;

    // 0x18153486f: mov r8, qword ptr [rbp - 0x158]
    r8 = v9427;

    // 0x18153487f: mov rsi, rcx
    rsi = v19828;

    // 0x181534889: mov rbx, rax
    rbx = v19822;

    // 0x18153488c: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v11507;

    // 0x1815348ab: mov r9, rbx
    r9 = v19866;

    // 0x1815348b2: mov rdx, qword ptr [rbp - 0x78]
    rdx = v14575;

    // 0x1815348b9: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v8243;

    // 0x1815348c7: or r13, qword ptr [rbp - 0x38]
    r13 = v18145;

    // 0x1815348cd: mov rax, rcx
    rax = v19912;

    // 0x181534907: or r13, qword ptr [rbp - 0x90]
    r13 = v18069;

    // 0x181534927: mov r14, r10
    r14 = v20055;

    // 0x18153492a: mov rsi, rax
    rsi = v20063;

    // 0x181534937: mov rax, qword ptr [rbp - 0xe0]
    rax = v8830;

    // 0x181534949: mov rbx, qword ptr [rbp - 0x20]
    rbx = v19828;

    // 0x18153494f: mov r8, r12
    r8 = v19870;

    // 0x18153495c: mov rsi, rax
    rsi = v20137;

    // 0x181534966: mov rax, qword ptr [rbp - 0x150]
    rax = v16317;

    // 0x181534971: mov r12, r9
    r12 = v19898;

    // 0x181534974: mov rax, qword ptr [rbp - 0xd0]
    rax = v16286;

    // 0x18153497e: mov r9, rsi
    r9 = v20153;

    // 0x181534989: mov r11, qword ptr [rbp - 0x70]
    r11 = v15679;

    // 0x181534997: mov rsi, qword ptr [rbp - 0x80]
    rsi = v16245;

    // 0x1815349b2: mov r8, qword ptr [rbp - 0x60]
    r8 = v14011;

    // 0x1815349ba: mov rax, qword ptr [rbp - 0x148]
    rax = v15108;

    // 0x1815349fd: mov rdx, rdi
    rdx = v20053;

    // 0x181534a10: mov rax, qword ptr [rbp - 0x138]
    rax = v20087;

    // 0x181534a34: mov r10, qword ptr [rbp - 0x48]
    r10 = v18700;

    // 0x181534a5b: mov rax, qword ptr [rbp - 0x100]
    rax = v19282;

    // 0x181534a62: mov rcx, qword ptr [rbp - 0x170]
    rcx = v7660;

    // 0x181534a71: mov rcx, qword ptr [rbp - 0x50]
    rcx = v19807;

    // 0x181534a75: mov r8, qword ptr [rbp - 0x158]
    r8 = v9427;

    // 0x181534a82: mov rax, r8
    rax = v20579;

    // 0x181534a9d: mov rax, qword ptr [rbp - 0xe0]
    rax = v8830;

    // 0x181534aad: mov r8, qword ptr [rbp - 0x90]
    r8 = v20145;

    // 0x181534af9: mov r12, qword ptr [rbp - 0x28]
    r12 = v20209;

    // 0x181534b62: mov rdx, qword ptr [rbp - 0x28]
    rdx = v20884;

    // 0x181534bf0: mov r8, qword ptr [rbp - 0x170]
    r8 = v7660;

    // 0x181534c04: mov rax, qword ptr [rbp - 0xe0]
    rax = v8830;

    // 0x181534c0e: mov rdx, rax
    rdx = v21328;

    // 0x181534c18: mov rax, qword ptr [rbp - 0x68]
    rax = v16965;

    // 0x181534c1c: mov rsi, qword ptr [rbp - 0x58]
    rsi = v17527;

    // 0x181534c2e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v19828;

    // 0x181534c3b: mov rsi, qword ptr [rbp - 0x40]
    rsi = v19870;

    // 0x181534c58: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v16354;

    // 0x181534cac: mov rsi, qword ptr [rbp - 0x90]
    rsi = v20717;

    // 0x181534cc8: mov rdx, qword ptr [rbp - 0x28]
    rdx = v20884;

    // 0x181534d03: mov rdx, qword ptr [rbp - 0x58]
    rdx = v17527;

    // 0x181534d0e: mov r9, rdx
    r9 = v21841;

    // 0x181534d1a: mov rdi, qword ptr [rbp - 0x68]
    rdi = v16965;

    // 0x181534d8e: mov rdx, qword ptr [rbp - 0x230]
    rdx = v3083;

    // 0x181534d95: mov rax, rdx
    rax = v22104;

    // 0x181534d98: and rax, 0xffffffffffffff00
    rax = t310;

    // 0x181534da1: or rcx, rax
    rcx = t311;

    // 0x181534dae: imul rax, rcx
    rax = t312;

    // 0x181534dbc: imul rsi, rcx
    rsi = t313;

    // 0x181534dc0: add rsi, rdx
    rsi = t314;

    // 0x181534dc3: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v9580;

    // 0x181534dd8: or r8, qword ptr [rbp - 0xf8]
    r8 = t315;

    // 0x181534ddf: mov rcx, r8
    rcx = v22162;

    // 0x181534de2: or rcx, qword ptr [rbp - 0xb8]
    rcx = v22169;

    // 0x181534de9: or rcx, qword ptr [rbp - 0xc0]
    rcx = v22171;

    // 0x181534df0: or rcx, qword ptr [rbp - 0x88]
    rcx = v22178;

    // 0x181534df7: imul rsi, rcx
    rsi = t316;

    // 0x181534dfb: add rsi, rax
    rsi = t317;

    // 0x181534e0c: mov r11, qword ptr [rbp - 0x168]
    r11 = v3287;

    // 0x181534e21: mov rax, r11
    rax = v22217;

    // 0x181534e27: mov r10, rax
    r10 = v22227;

    // 0x181534e2a: mov rcx, rdx
    rcx = v22228;

    // 0x181534e2d: add rcx, rsi
    rcx = v22219;

    // 0x181534e48: mov rax, r11
    rax = v22217;

    // 0x181534e4e: mov rsi, rax
    rsi = v22254;

    // 0x181534e51: mov r11, rdx
    r11 = v22255;

    // 0x181534e54: add r11, r9
    r11 = v22246;

    // 0x181534e57: add rsi, qword ptr [rbp - 0x240]
    rsi = v3109;

    // 0x181534e65: mov rax, qword ptr [rbp - 0x160]
    rax = v9682;

    // 0x181534e73: add rdx, r11
    rdx = v22289;

    // 0x181534e76: add rax, r10
    rax = v22232;

    // 0x181534ec9: mov r11, rsi
    r11 = v22413;

    // 0x181534ecc: xor r11, r10
    r11 = v22420;

    // 0x181534ed3: mov rcx, r11
    rcx = v22431;

    // 0x181534eda: mov r9, r11
    r9 = v22431;

    // 0x181534ef5: mov r11, rsi
    r11 = v22413;

    // 0x181534ef8: xor r11, r10
    r11 = v22471;

    // 0x181534eff: mov rcx, r11
    rcx = v22482;

    // 0x181534f06: mov rbx, r11
    rbx = v22482;

    // 0x181534f31: mov rbx, rsi
    rbx = v22413;

    // 0x181534f34: xor rbx, r11
    rbx = v22538;

    // 0x181534f3b: mov rcx, rbx
    rcx = v22549;

    // 0x181534f42: mov r14, rbx
    r14 = v22549;

    // 0x181534f6d: xor rsi, rbx
    rsi = v22605;

    // 0x181534f74: mov rcx, rsi
    rcx = v22614;

    // 0x181534f7b: mov r14, rsi
    r14 = v22614;

    // 0x181534f85: or r11, r10
    r11 = v22531;

    // 0x181534f9f: or rcx, r11
    rcx = v22643;

    // 0x181534fc6: mov edx, 0x7ff
    rdx = 0x7ff;

    // 0x181534fe3: mov edi, 0xffff
    rdi = 0xffff;

    // 0x181534ff2: mov r14, r9
    r14 = v22753;

    // 0x181534ff5: xor r14, rbx
    r14 = v22762;

    // 0x181534ffc: mov rcx, r14
    rcx = v22773;

    // 0x181535003: mov r11, r14
    r11 = v22773;

    // 0x181535017: mov r12, r9
    r12 = v22753;

    // 0x18153501a: xor r12, r15
    r12 = v22802;

    // 0x181535021: mov rcx, r12
    rcx = v22813;

    // 0x181535028: mov r10, r12
    r10 = v22813;

    // 0x18153502f: shr r10, cl
    r10 = v22828;

    // 0x18153505a: mov r14, r9
    r14 = v22753;

    // 0x18153505d: xor r14, r11
    r14 = v22880;

    // 0x181535064: mov rcx, r14
    rcx = v22891;

    // 0x18153506b: mov r15, r14
    r15 = v22891;

    // 0x181535072: shr r15, cl
    r15 = v22906;

    // 0x18153508c: or r11, rbx
    r11 = v22873;

    // 0x181535099: xor r9, rbx
    r9 = v22954;

    // 0x1815350a0: mov rcx, r9
    rcx = v22963;

    // 0x1815350a7: mov r14, r9
    r14 = v22963;

    // 0x1815350c8: or rcx, r11
    rcx = v22947;

    // 0x18153510b: mov r10, r9
    r10 = v23091;

    // 0x18153510e: xor r10, r14
    r10 = v23098;

    // 0x181535115: mov rcx, r10
    rcx = v23109;

    // 0x18153511c: mov r11, r10
    r11 = v23109;

    // 0x181535133: mov r12, r9
    r12 = v23091;

    // 0x181535136: xor r12, r15
    r12 = v23145;

    // 0x18153513d: mov rcx, r12
    rcx = v23156;

    // 0x181535144: mov r10, r12
    r10 = v23156;

    // 0x181535166: mov r15, r9
    r15 = v23091;

    // 0x181535169: xor r15, r14
    r15 = v23207;

    // 0x181535170: mov rcx, r15
    rcx = v23218;

    // 0x181535177: mov r12, r15
    r12 = v23218;

    // 0x18153518b: xor r13, r11
    r13 = 0x0;

    // 0x181535198: xor r9, rax
    r9 = v23256;

    // 0x18153519f: mov rcx, r9
    rcx = v23265;

    // 0x1815351a6: mov r11, r9
    r11 = v23265;

    // 0x1815351c7: or rcx, r13
    rcx = v23249;

    // 0x1815351e3: or bl, sil
    rbx = 0xd88934655ae8d603;

    // 0x1815351e6: or r9, rcx
    r9 = v23321;

    // 0x1815351f1: sete sil
    rsi = 0xc55260fe3c813401;

    // 0x181535210: mov eax, 0x3fff
    rax = 0x3fff;

    // 0x18153522f: mov r14, r9
    r14 = v23444;

    // 0x181535232: xor r14, r11
    r14 = v23451;

    // 0x181535239: mov rcx, r14
    rcx = v23462;

    // 0x181535240: mov r10, r14
    r10 = v23462;

    // 0x181535257: mov r12, r9
    r12 = v23444;

    // 0x18153525a: xor r12, r15
    r12 = v23498;

    // 0x181535261: mov rcx, r12
    rcx = v23509;

    // 0x181535268: mov r14, r12
    r14 = v23509;

    // 0x181535272: imul r10, r11
    r10 = 0xec6652a0cd4188b0;

    // 0x18153528a: mov r15, r9
    r15 = v23444;

    // 0x18153528d: xor r15, r11
    r15 = v23560;

    // 0x181535290: imul r15, r11
    r15 = 0x63c025b2724045c9;

    // 0x181535294: mov rcx, r15
    rcx = v23571;

    // 0x18153529b: mov r12, r15
    r12 = v23571;

    // 0x1815352b9: xor r12, r10
    r12 = 0x38bb9e6f55a8cecd;

    // 0x1815352c9: or r11, rcx
    r11 = v23602;

    // 0x1815352cc: movabs r14, 0x16dda6a49455974b
    r14 = 0x16dda6a49455974b;

    // 0x1815352d6: xor r9, r14
    r9 = v23643;

    // 0x1815352d9: imul r9, r14
    r9 = 0x7f502fa489378ff9;

    // 0x1815352dd: mov rcx, r9
    rcx = v23652;

    // 0x1815352e0: shr rcx, 0x3c
    rcx = 0x7;

    // 0x1803e431f: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x43;
    *(uint64_t*)0x7fff001fee38 = 0x1803e4324;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t318;
    *(uint8_t*)0x7fff001fee4e = t319;
    *(uint8_t*)0x7fff001fee4d = t320;
    *(uint8_t*)0x7fff001fee4c = t321;
    *(uint8_t*)0x7fff001fee4b = t322;
    *(uint8_t*)0x7fff001fee4a = t323;
    *(uint8_t*)0x7fff001fee49 = t324;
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
    *(uint8_t*)0x7fff001fee7f = t325;
    *(uint8_t*)0x7fff001fee7e = t326;
    *(uint8_t*)0x7fff001fee7d = t327;
    *(uint8_t*)0x7fff001fee7c = t328;
    *(uint8_t*)0x7fff001fee7b = t329;
    *(uint8_t*)0x7fff001fee7a = t330;
    *(uint8_t*)0x7fff001fee79 = t331;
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
    *(uint8_t*)0x7fff001fee27 = t332;
    *(uint8_t*)0x7fff001fee26 = t333;
    *(uint8_t*)0x7fff001fee25 = t334;
    *(uint8_t*)0x7fff001fee24 = t335;
    *(uint8_t*)0x7fff001fee23 = t336;
    *(uint8_t*)0x7fff001fee22 = t337;
    *(uint8_t*)0x7fff001fee21 = t338;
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
    *(uint8_t*)0x7fff001feebf = t339;
    *(uint8_t*)0x7fff001feebe = t340;
    *(uint8_t*)0x7fff001feebd = t341;
    *(uint8_t*)0x7fff001feebc = t342;
    *(uint8_t*)0x7fff001feebb = t343;
    *(uint8_t*)0x7fff001feeba = t344;
    *(uint8_t*)0x7fff001feeb9 = t345;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t346;
    *(uint8_t*)0x7fff001feec6 = t347;
    *(uint8_t*)0x7fff001feec5 = t348;
    *(uint8_t*)0x7fff001feec4 = t349;
    *(uint8_t*)0x7fff001feec3 = t350;
    *(uint8_t*)0x7fff001feec2 = t351;
    *(uint8_t*)0x7fff001feec1 = t352;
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
    *(uint8_t*)0x7fff001feee7 = t353;
    *(uint8_t*)0x7fff001feee6 = t354;
    *(uint8_t*)0x7fff001feee5 = t355;
    *(uint8_t*)0x7fff001feee4 = t356;
    *(uint8_t*)0x7fff001feee3 = t357;
    *(uint8_t*)0x7fff001feee2 = t358;
    *(uint8_t*)0x7fff001feee1 = t359;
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
    *(uint8_t*)0x7fff001feeff = t360;
    *(uint8_t*)0x7fff001feefe = t361;
    *(uint8_t*)0x7fff001feefd = t362;
    *(uint8_t*)0x7fff001feefc = t363;
    *(uint8_t*)0x7fff001feefb = t364;
    *(uint8_t*)0x7fff001feefa = t365;
    *(uint8_t*)0x7fff001feef9 = t366;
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
    *(uint8_t*)0x7fff001fef0f = t367;
    *(uint8_t*)0x7fff001fef0e = t368;
    *(uint8_t*)0x7fff001fef0d = t369;
    *(uint8_t*)0x7fff001fef0c = t370;
    *(uint8_t*)0x7fff001fef0b = t371;
    *(uint8_t*)0x7fff001fef0a = t372;
    *(uint8_t*)0x7fff001fef09 = t373;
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
    *(uint8_t*)0x7fff001fef37 = t374;
    *(uint8_t*)0x7fff001fef36 = t375;
    *(uint8_t*)0x7fff001fef35 = t376;
    *(uint8_t*)0x7fff001fef34 = t377;
    *(uint8_t*)0x7fff001fef33 = t378;
    *(uint8_t*)0x7fff001fef32 = t379;
    *(uint8_t*)0x7fff001fef31 = t380;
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
    *(uint8_t*)0x7fff001fef67 = t381;
    *(uint8_t*)0x7fff001fef66 = t382;
    *(uint8_t*)0x7fff001fef65 = t383;
    *(uint8_t*)0x7fff001fef64 = t384;
    *(uint8_t*)0x7fff001fef63 = t385;
    *(uint8_t*)0x7fff001fef62 = t386;
    *(uint8_t*)0x7fff001fef61 = t387;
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
    *(uint8_t*)0x7fff001fef7f = t388;
    *(uint8_t*)0x7fff001fef7e = t389;
    *(uint8_t*)0x7fff001fef7d = t390;
    *(uint8_t*)0x7fff001fef7c = t391;
    *(uint8_t*)0x7fff001fef7b = t392;
    *(uint8_t*)0x7fff001fef7a = t393;
    *(uint8_t*)0x7fff001fef79 = t394;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t395;
    *(uint8_t*)0x7fff001fefbe = t396;
    *(uint8_t*)0x7fff001fefbd = t397;
    *(uint8_t*)0x7fff001fefbc = t398;
    *(uint8_t*)0x7fff001fefbb = t399;
    *(uint8_t*)0x7fff001fefba = t400;
    *(uint8_t*)0x7fff001fefb9 = t401;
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

    // 0x1803e432e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1814a848c: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x72;
    *(uint8_t*)0x7fff001fee46 = 0x86;
    *(uint8_t*)0x7fff001fee45 = 0x5c;
    *(uint8_t*)0x7fff001fee44 = 0x25;
    *(uint8_t*)0x7fff001fee43 = 0xdb;
    *(uint8_t*)0x7fff001fee42 = 0x48;
    *(uint8_t*)0x7fff001fee41 = 0x56;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1814a849d: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xdb;
    *(uint8_t*)0x7fff001fefde = 0x7;
    *(uint8_t*)0x7fff001fefdd = 0xd;
    *(uint8_t*)0x7fff001fefdc = 0x34;
    *(uint8_t*)0x7fff001fefdb = 0x17;
    *(uint8_t*)0x7fff001fefda = 0xa0;
    *(uint8_t*)0x7fff001fefd9 = 0x18;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181531808: push rbp
    *(uint8_t*)0x7fff001fee37 = t395;
    *(uint8_t*)0x7fff001fee36 = t396;
    *(uint8_t*)0x7fff001fee35 = t397;
    *(uint8_t*)0x7fff001fee34 = t398;
    *(uint8_t*)0x7fff001fee33 = t399;
    *(uint8_t*)0x7fff001fee32 = t400;
    *(uint8_t*)0x7fff001fee31 = t401;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181531817: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x72;
    *(uint8_t*)0x7fff001fec9e = 0x86;
    *(uint8_t*)0x7fff001fec9d = 0x5c;
    *(uint8_t*)0x7fff001fec9c = 0x25;
    *(uint8_t*)0x7fff001fec9b = 0xdb;
    *(uint8_t*)0x7fff001fec9a = 0x48;
    *(uint8_t*)0x7fff001fec99 = 0x56;
    *(uint64_t*)0x7fff001fec98 = v2792;

    // 0x181531867: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa6322267d157b84;

    // 0x18153186e: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v2867;

    // 0x181531877: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t402;
    *(uint8_t*)0x7fff001fed56 = t403;
    *(uint8_t*)0x7fff001fed55 = t404;
    *(uint8_t*)0x7fff001fed54 = t405;
    *(uint8_t*)0x7fff001fed53 = t406;
    *(uint8_t*)0x7fff001fed52 = t407;
    *(uint8_t*)0x7fff001fed51 = t408;
    *(uint64_t*)0x7fff001fed50 = v2880;

    // 0x18153188a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7cb97dd67cc1fbc8;

    // 0x181531890: mov dword ptr [rbp - 0xc0], ebx
    *(uint32_t*)0x7fff001fed70 = 0x1;

    // 0x1815318a0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7cb97dd67cc1fbc7;

    // 0x1815318c1: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2966;

    // 0x1815318ca: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2979;

    // 0x1815318d3: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t409;
    *(uint8_t*)0x7fff001fedc6 = t410;
    *(uint8_t*)0x7fff001fedc5 = t411;
    *(uint8_t*)0x7fff001fedc4 = t412;
    *(uint8_t*)0x7fff001fedc3 = t413;
    *(uint8_t*)0x7fff001fedc2 = t414;
    *(uint8_t*)0x7fff001fedc1 = t415;
    *(uint64_t*)0x7fff001fedc0 = v2992;

    // 0x1815318dc: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x1;
    *(uint8_t*)0x7fff001feb9b = 0x7f;
    *(uint8_t*)0x7fff001feb9a = 0xff;
    *(uint8_t*)0x7fff001feb99 = 0xb6;
    *(uint64_t*)0x7fff001feb98 = v3005;

    // 0x1815318e8: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t416;
    *(uint8_t*)0x7fff001fed86 = t417;
    *(uint8_t*)0x7fff001fed85 = t418;
    *(uint8_t*)0x7fff001fed84 = t419;
    *(uint8_t*)0x7fff001fed83 = t420;
    *(uint8_t*)0x7fff001fed82 = t421;
    *(uint8_t*)0x7fff001fed81 = t422;
    *(uint64_t*)0x7fff001fed80 = v3018;

    // 0x1815318f7: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t423;
    *(uint8_t*)0x7fff001fedb6 = t424;
    *(uint8_t*)0x7fff001fedb5 = t425;
    *(uint8_t*)0x7fff001fedb4 = t426;
    *(uint8_t*)0x7fff001fedb3 = t427;
    *(uint8_t*)0x7fff001fedb2 = t428;
    *(uint8_t*)0x7fff001fedb1 = t429;
    *(uint64_t*)0x7fff001fedb0 = v3031;

    // 0x181531903: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t430;
    *(uint8_t*)0x7fff001fed7e = t431;
    *(uint8_t*)0x7fff001fed7d = t432;
    *(uint8_t*)0x7fff001fed7c = t433;
    *(uint8_t*)0x7fff001fed7b = t434;
    *(uint8_t*)0x7fff001fed7a = t435;
    *(uint8_t*)0x7fff001fed79 = t436;
    *(uint64_t*)0x7fff001fed78 = v3044;

    // 0x181531912: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t437;
    *(uint8_t*)0x7fff001fed3e = t438;
    *(uint8_t*)0x7fff001fed3d = t439;
    *(uint8_t*)0x7fff001fed3c = t440;
    *(uint8_t*)0x7fff001fed3b = t441;
    *(uint8_t*)0x7fff001fed3a = t442;
    *(uint8_t*)0x7fff001fed39 = t443;
    *(uint64_t*)0x7fff001fed38 = v3057;

    // 0x181531921: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3070;

    // 0x18153192d: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = t444;
    *(uint8_t*)0x7fff001fec06 = t445;
    *(uint8_t*)0x7fff001fec05 = t446;
    *(uint8_t*)0x7fff001fec04 = t447;
    *(uint8_t*)0x7fff001fec03 = t448;
    *(uint8_t*)0x7fff001fec02 = t449;
    *(uint8_t*)0x7fff001fec01 = t450;
    *(uint64_t*)0x7fff001fec00 = v3083;

    // 0x18153193c: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v3096;

    // 0x18153194b: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v3109;

    // 0x18153195a: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3122;

    // 0x181531969: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v3135;

    // 0x181531978: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v3148;

    // 0x181531987: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3161;

    // 0x1815319c4: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v2948;

    // 0x1815319dd: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfc09eda50142faec;

    // 0x1815319e3: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0xdb;
    *(uint8_t*)0x7fff001fed26 = 0x7;
    *(uint8_t*)0x7fff001fed25 = 0xd;
    *(uint8_t*)0x7fff001fed24 = 0x34;
    *(uint8_t*)0x7fff001fed23 = 0x17;
    *(uint8_t*)0x7fff001fed22 = 0xa0;
    *(uint8_t*)0x7fff001fed21 = 0x18;
    *(uint64_t*)0x7fff001fed20 = v2807;

    // 0x1815319f0: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3270;

    // 0x181531a01: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3287;

    // 0x181531a1d: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x181531a25: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3328;

    // 0x181531a2e: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x181531a47: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v3383;

    // 0x181531a50: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x7ffe00;

    // 0x181531aad: mov eax, r10d
    *(bytes<0>*)<sym> = t451;

    // 0x181531ab0: and eax, 0x7ffffc
    *(bytes<0>*)<sym> = t452;

    // 0x181531ab8: mov dword ptr [rbp - 0xf0], eax
    *(uint8_t*)0x7fff001fed43 = t453;
    *(uint8_t*)0x7fff001fed42 = t454;
    *(uint8_t*)0x7fff001fed41 = t455;
    *(uint32_t*)0x7fff001fed40 = v3504;

    // 0x181531abe: lea ecx, [rsi + r10]
    *(bytes<0>*)<sym> = t451;

    // 0x181531ac7: and ecx, eax
    *(bytes<0>*)<sym> = t456;

    // 0x181531ac9: mov qword ptr [rbp - 0x280], r12
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x7f;
    *(uint8_t*)0x7fff001febb4 = 0xff;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x1f;
    *(uint8_t*)0x7fff001febb1 = 0xee;
    *(uint64_t*)0x7fff001febb0 = v2673;

    // 0x181531ade: mov ebx, r14d
    *(bytes<0>*)<sym> = t457;

    // 0x181531ae1: and ebx, eax
    *(bytes<0>*)<sym> = t458;

    // 0x181531ae5: cmp r8d, ecx
    *(bytes<0>*)<sym> = t459;

    // 0x181531aec: add r12d, edi
    *(bytes<0>*)<sym> = t460;

    // 0x181531aef: lea r8d, [r12 + r14]
    *(bytes<0>*)<sym> = t461;

    // 0x181531afd: and edx, eax
    *(bytes<0>*)<sym> = t462;

    // 0x181531b0a: add esi, r8d
    *(bytes<0>*)<sym> = t463;

    // 0x181531b0f: cmp ebx, edx
    *(bytes<0>*)<sym> = t464;

    // 0x181531b16: test r12d, 0x7fffff
    *(bytes<0>*)<sym> = t465;

    // 0x181531b20: and edx, edi
    *(bytes<0>*)<sym> = t466;

    // 0x181531b22: or edx, eax
    *(bytes<0>*)<sym> = t467;

    // 0x181531b24: add edx, esi
    *(bytes<0>*)<sym> = t468;

    // 0x181531b69: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3794;

    // 0x181531bc1: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x181531bdb: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x7ffe00;

    // 0x181531c0f: add r10d, eax
    *(bytes<0>*)<sym> = t451;

    // 0x181531c12: and r10d, r13d
    *(bytes<0>*)<sym> = t469;

    // 0x181531c20: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v3987;

    // 0x181531c2d: cmp dword ptr [rbp - 0xf0], r10d
    *(bytes<0>*)<sym> = t470;

    // 0x181531c37: add ecx, eax
    *(bytes<0>*)<sym> = t471;

    // 0x181531c39: add r14d, ecx
    *(bytes<0>*)<sym> = t472;

    // 0x181531c4a: add esi, r8d
    *(bytes<0>*)<sym> = t463;

    // 0x181531c4d: and edx, edi
    *(bytes<0>*)<sym> = t473;

    // 0x181531c51: cmp ebx, edx
    *(bytes<0>*)<sym> = t474;

    // 0x181531c59: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = t475;

    // 0x181531c62: and edx, eax
    *(bytes<0>*)<sym> = t476;

    // 0x181531c64: or edx, edi
    *(bytes<0>*)<sym> = t477;

    // 0x181531c66: add edx, esi
    *(bytes<0>*)<sym> = t478;

    // 0x181531c99: mov dword ptr [rbp - 0x130], edx
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint8_t*)0x7fff001fed00 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x181531cd8: mov qword ptr [rbp - 0x258], rsi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0xa9;
    *(uint8_t*)0x7fff001febd9 = 0x47;
    *(uint64_t*)0x7fff001febd8 = v4285;

    // 0x181531cec: mov qword ptr [rbp - 0x260], rdi
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0xa9;
    *(uint8_t*)0x7fff001febd1 = 0x47;
    *(uint64_t*)0x7fff001febd0 = v4276;

    // 0x181531d2e: mov qword ptr [rbp - 0x278], r10
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v4451;

    // 0x181531d56: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v4493;

    // 0x181531d5f: cmp di, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181531d68: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181531d94: mov dword ptr [rbp - 0x128], r11d
    *(uint8_t*)0x7fff001fed0b = 0xa9;
    *(uint8_t*)0x7fff001fed0a = 0x47;
    *(uint8_t*)0x7fff001fed09 = 0xc5;
    *(uint8_t*)0x7fff001fed08 = 0xf5;
    *(uint32_t*)0x7fff001fed08 = 0xa947c5f5;

    // 0x181531db1: cmp r8w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181531dbc: test r8d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181531dcd: cmp r10w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181531dd8: test edx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181531e2e: mov dword ptr [rbp - 0x12c], r15d
    *(uint8_t*)0x7fff001fed07 = 0xf5;
    *(uint8_t*)0x7fff001fed06 = 0xc5;
    *(uint8_t*)0x7fff001fed05 = 0x47;
    *(uint8_t*)0x7fff001fed04 = 0xa9;
    *(uint32_t*)0x7fff001fed04 = 0xf5c547a9;

    // 0x181531f31: cmp r8, rcx
    *(bytes<0>*)<sym> = t479;

    // 0x181531f3c: and ecx, eax
    *(bytes<0>*)<sym> = t480;

    // 0x181532005: mov qword ptr [rbp - 0x268], rsi
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v5384;

    // 0x181532019: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = t481;
    *(uint8_t*)0x7fff001fecae = t482;
    *(uint8_t*)0x7fff001fecad = t483;
    *(uint8_t*)0x7fff001fecac = t484;
    *(uint8_t*)0x7fff001fecab = t485;
    *(uint8_t*)0x7fff001fecaa = t486;
    *(uint8_t*)0x7fff001feca9 = t487;
    *(uint64_t*)0x7fff001feca8 = v5224;

    // 0x18153202b: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = t488;
    *(uint8_t*)0x7fff001fed46 = t489;
    *(uint8_t*)0x7fff001fed45 = t490;
    *(uint8_t*)0x7fff001fed44 = t491;
    *(uint8_t*)0x7fff001fed43 = t492;
    *(uint8_t*)0x7fff001fed42 = t493;
    *(uint8_t*)0x7fff001fed41 = t494;
    *(uint64_t*)0x7fff001fed40 = v5431;

    // 0x181532075: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xcb6d3715642a71a0;

    // 0x1815320ad: mov qword ptr [rbp - 0x270], rsi
    *(uint8_t*)0x7fff001febc7 = 0x8e;
    *(uint8_t*)0x7fff001febc6 = 0x8c;
    *(uint8_t*)0x7fff001febc5 = 0x91;
    *(uint8_t*)0x7fff001febc4 = 0x1d;
    *(uint8_t*)0x7fff001febc3 = 0x34;
    *(uint8_t*)0x7fff001febc2 = 0xbe;
    *(uint8_t*)0x7fff001febc1 = 0xb2;
    *(uint64_t*)0x7fff001febc0 = v5592;

    // 0x1815320ff: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5684;

    // 0x1815321c8: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v5921;

    // 0x1815321f5: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v5978;

    // 0x181532238: mov qword ptr [rbp - 0x250], rdi
    *(uint8_t*)0x7fff001febe7 = t495;
    *(uint8_t*)0x7fff001febe6 = t496;
    *(uint8_t*)0x7fff001febe5 = t497;
    *(uint8_t*)0x7fff001febe4 = t498;
    *(uint8_t*)0x7fff001febe3 = t499;
    *(uint8_t*)0x7fff001febe2 = t500;
    *(uint8_t*)0x7fff001febe1 = t501;
    *(uint64_t*)0x7fff001febe0 = v6062;

    // 0x181532255: and esi, r8d
    *(bytes<0>*)<sym> = t502;

    // 0x181532258: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t503;
    *(uint8_t*)0x7fff001fed3e = t504;
    *(uint8_t*)0x7fff001fed3d = t505;
    *(uint8_t*)0x7fff001fed3c = t506;
    *(uint8_t*)0x7fff001fed3b = t507;
    *(uint8_t*)0x7fff001fed3a = t508;
    *(uint8_t*)0x7fff001fed39 = t509;
    *(uint64_t*)0x7fff001fed38 = v6109;

    // 0x181532267: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t510;
    *(uint8_t*)0x7fff001feda6 = t511;
    *(uint8_t*)0x7fff001feda5 = t512;
    *(uint8_t*)0x7fff001feda4 = t513;
    *(uint8_t*)0x7fff001feda3 = t514;
    *(uint8_t*)0x7fff001feda2 = t515;
    *(uint8_t*)0x7fff001feda1 = t516;
    *(uint64_t*)0x7fff001feda0 = v6131;

    // 0x1815322f8: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6281;

    // 0x181532310: cmp r14, rax
    *(bytes<0>*)<sym> = t517;

    // 0x181532354: cmp r8, rax
    *(bytes<0>*)<sym> = t518;

    // 0x181532398: cmp r8, rax
    *(bytes<0>*)<sym> = t519;

    // 0x1815323fd: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = t520;
    *(uint8_t*)0x7fff001febfe = t521;
    *(uint8_t*)0x7fff001febfd = t522;
    *(uint8_t*)0x7fff001febfc = t523;
    *(uint8_t*)0x7fff001febfb = t524;
    *(uint8_t*)0x7fff001febfa = t525;
    *(uint8_t*)0x7fff001febf9 = t526;
    *(uint64_t*)0x7fff001febf8 = v6573;

    // 0x18153241f: mov ecx, r15d
    *(bytes<0>*)<sym> = t527;

    // 0x181532427: movzx ecx, cl
    *(bytes<0>*)<sym> = t528;
    *(bytes<0>*)<sym> = t529;

    // 0x181532434: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6647;

    // 0x18153244b: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = t530;
    *(uint8_t*)0x7fff001fed46 = t531;
    *(uint8_t*)0x7fff001fed45 = t532;
    *(uint8_t*)0x7fff001fed44 = t533;
    *(uint8_t*)0x7fff001fed43 = t534;
    *(uint8_t*)0x7fff001fed42 = t535;
    *(uint8_t*)0x7fff001fed41 = t536;
    *(uint64_t*)0x7fff001fed40 = v6681;

    // 0x18153247e: mov qword ptr [rbp - 0x218], rsi
    *(uint8_t*)0x7fff001fec1f = t537;
    *(uint8_t*)0x7fff001fec1e = t538;
    *(uint8_t*)0x7fff001fec1d = t539;
    *(uint8_t*)0x7fff001fec1c = t540;
    *(uint8_t*)0x7fff001fec1b = t541;
    *(uint8_t*)0x7fff001fec1a = t542;
    *(uint8_t*)0x7fff001fec19 = t543;
    *(uint64_t*)0x7fff001fec18 = v6747;

    // 0x1815324ae: mov qword ptr [rbp - 0x220], rdx
    *(uint8_t*)0x7fff001fec17 = t544;
    *(uint8_t*)0x7fff001fec16 = t545;
    *(uint8_t*)0x7fff001fec15 = t546;
    *(uint8_t*)0x7fff001fec14 = t547;
    *(uint8_t*)0x7fff001fec13 = t548;
    *(uint8_t*)0x7fff001fec12 = t549;
    *(uint8_t*)0x7fff001fec11 = t550;
    *(uint64_t*)0x7fff001fec10 = v6807;

    // 0x1815324b8: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t551;
    *(uint8_t*)0x7fff001fecbe = t552;
    *(uint8_t*)0x7fff001fecbd = t553;
    *(uint8_t*)0x7fff001fecbc = t554;
    *(uint8_t*)0x7fff001fecbb = t555;
    *(uint8_t*)0x7fff001fecba = t556;
    *(uint8_t*)0x7fff001fecb9 = t557;
    *(uint64_t*)0x7fff001fecb8 = v6822;

    // 0x1815324d9: mov edx, eax
    *(bytes<0>*)<sym> = t558;

    // 0x1815324e0: and edx, ecx
    *(bytes<0>*)<sym> = t559;

    // 0x1815324e6: lea r13d, [rax + rsi]
    *(bytes<0>*)<sym> = t560;

    // 0x1815324ea: and r13d, ecx
    *(bytes<0>*)<sym> = t561;

    // 0x1815324f4: mov edi, esi
    *(bytes<0>*)<sym> = t562;

    // 0x1815324f6: and edi, ecx
    *(bytes<0>*)<sym> = t563;

    // 0x1815324ff: cmp edx, r13d
    *(bytes<0>*)<sym> = t564;

    // 0x18153250c: add edx, ecx
    *(bytes<0>*)<sym> = t565;

    // 0x18153250e: add esi, edx
    *(bytes<0>*)<sym> = t566;

    // 0x181532520: add eax, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t567;

    // 0x181532526: and edx, ebx
    *(bytes<0>*)<sym> = t568;

    // 0x18153252a: cmp edi, edx
    *(bytes<0>*)<sym> = t569;

    // 0x181532532: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = t570;

    // 0x18153253c: and edx, ecx
    *(bytes<0>*)<sym> = t571;

    // 0x18153253e: or edx, esi
    *(bytes<0>*)<sym> = t572;

    // 0x181532540: add edx, eax
    *(bytes<0>*)<sym> = t573;

    // 0x18153256a: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = t574;
    *(uint8_t*)0x7fff001fec0e = t575;
    *(uint8_t*)0x7fff001fec0d = t576;
    *(uint8_t*)0x7fff001fec0c = t577;
    *(uint8_t*)0x7fff001fec0b = t578;
    *(uint8_t*)0x7fff001fec0a = t579;
    *(uint8_t*)0x7fff001fec09 = t580;
    *(uint64_t*)0x7fff001fec08 = v7083;

    // 0x18153258a: mov byte ptr [rbp - 0x17], al
    *(uint8_t*)0x7fff001fee19 = 0x0;

    // 0x1815325a6: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815325ae: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815325bc: mov qword ptr [rbp - 0x1f8], r8
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v7210;

    // 0x1815325e3: cmp sil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815325ea: mov r8d, edi
    *(bytes<0>*)<sym> = t581;

    // 0x1815325f0: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815325fe: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181532614: mov byte ptr [rbp - 0x16], r8b
    *(uint8_t*)0x7fff001fee1a = 0x0;

    // 0x181532618: mov eax, r8d
    *(bytes<0>*)<sym> = t582;

    // 0x18153270c: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v7660;

    // 0x18153272b: mov dword ptr [rbp - 0x124], edx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint32_t*)0x7fff001fed0c = 0x0;

    // 0x181532748: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181532753: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181532761: mov qword ptr [rbp - 0x1e8], r9
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v7802;

    // 0x181532782: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181532792: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153279d: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815327b4: mov byte ptr [rbp - 0x15], dl
    *(uint8_t*)0x7fff001fee1b = 0x0;

    // 0x1815328b2: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8243;

    // 0x1815328ee: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815328f4: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181532922: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181532934: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153293a: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815329cc: mov qword ptr [rbp - 0x1d8], r11
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v8553;

    // 0x181532a4f: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8830;

    // 0x181532a8c: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181532a94: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181532abe: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181532ac9: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181532ad5: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181532b63: mov qword ptr [rbp - 0x1d0], r9
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v9150;

    // 0x181532bf0: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v9427;

    // 0x181532c07: mov qword ptr [rbp - 0x1f0], r10
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0xff;
    *(uint8_t*)0x7fff001fec42 = 0xff;
    *(uint8_t*)0x7fff001fec41 = 0xff;
    *(uint64_t*)0x7fff001fec40 = v9458;

    // 0x181532c75: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v9580;

    // 0x181532ca2: movzx eax, al
    *(bytes<0>*)<sym> = t583;
    *(bytes<0>*)<sym> = t584;

    // 0x181532cec: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = t585;
    *(uint8_t*)0x7fff001fecd6 = t586;
    *(uint8_t*)0x7fff001fecd5 = t587;
    *(uint8_t*)0x7fff001fecd4 = t588;
    *(uint8_t*)0x7fff001fecd3 = t589;
    *(uint8_t*)0x7fff001fecd2 = t590;
    *(uint8_t*)0x7fff001fecd1 = t591;
    *(uint64_t*)0x7fff001fecd0 = v9682;

    // 0x181532d00: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = t592;
    *(uint8_t*)0x7fff001fec26 = t593;
    *(uint8_t*)0x7fff001fec25 = t594;
    *(uint8_t*)0x7fff001fec24 = t595;
    *(uint8_t*)0x7fff001fec23 = t596;
    *(uint8_t*)0x7fff001fec22 = t597;
    *(uint8_t*)0x7fff001fec21 = t598;
    *(uint64_t*)0x7fff001fec20 = v9763;

    // 0x181532d0a: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec2f = t599;
    *(uint8_t*)0x7fff001fec2e = t600;
    *(uint8_t*)0x7fff001fec2d = t601;
    *(uint8_t*)0x7fff001fec2c = t602;
    *(uint8_t*)0x7fff001fec2b = t603;
    *(uint8_t*)0x7fff001fec2a = t604;
    *(uint8_t*)0x7fff001fec29 = t605;
    *(uint64_t*)0x7fff001fec28 = v9782;

    // 0x181532d2d: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t606;
    *(uint8_t*)0x7fff001fed4e = t607;
    *(uint8_t*)0x7fff001fed4d = t608;
    *(uint8_t*)0x7fff001fed4c = t609;
    *(uint8_t*)0x7fff001fed4b = t610;
    *(uint8_t*)0x7fff001fed4a = t611;
    *(uint8_t*)0x7fff001fed49 = t612;
    *(uint64_t*)0x7fff001fed48 = v9819;

    // 0x181532d6e: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = t613;
    *(uint8_t*)0x7fff001fec36 = t614;
    *(uint8_t*)0x7fff001fec35 = t615;
    *(uint8_t*)0x7fff001fec34 = t616;
    *(uint8_t*)0x7fff001fec33 = t617;
    *(uint8_t*)0x7fff001fec32 = t618;
    *(uint8_t*)0x7fff001fec31 = t619;
    *(uint64_t*)0x7fff001fec30 = v9882;

    // 0x181532d93: mov eax, ecx
    *(bytes<0>*)<sym> = t620;

    // 0x181532d99: and eax, r13d
    *(bytes<0>*)<sym> = t621;

    // 0x181532d9c: add eax, eax
    *(bytes<0>*)<sym> = t622;

    // 0x181532d9e: lea r12d, [rcx + r13]
    *(bytes<0>*)<sym> = t623;

    // 0x181532da5: sub r12d, eax
    *(bytes<0>*)<sym> = t624;

    // 0x181532db6: and eax, edx
    *(bytes<0>*)<sym> = t625;

    // 0x181532dc2: and esi, edi
    *(bytes<0>*)<sym> = t626;

    // 0x181532dc4: and r12d, edi
    *(bytes<0>*)<sym> = t627;

    // 0x181532dd5: lea r9d, [r8 + r10]
    *(bytes<0>*)<sym> = t628;

    // 0x181532dde: cmp edx, esi
    *(bytes<0>*)<sym> = t629;

    // 0x181532de6: cmp r12d, esi
    *(bytes<0>*)<sym> = t630;

    // 0x181532dec: add r9d, edi
    *(bytes<0>*)<sym> = t631;

    // 0x181532df2: sub r9d, eax
    *(bytes<0>*)<sym> = t632;

    // 0x181532df5: sub r9d, edx
    *(bytes<0>*)<sym> = t633;

    // 0x181532e10: and r13d, ecx
    *(bytes<0>*)<sym> = t634;

    // 0x181532e18: and ebx, ecx
    *(bytes<0>*)<sym> = t635;

    // 0x181532e1a: and r11d, ecx
    *(bytes<0>*)<sym> = t636;

    // 0x181532e28: cmp r10d, ebx
    *(bytes<0>*)<sym> = t637;

    // 0x181532e2f: add r8d, edi
    *(bytes<0>*)<sym> = t638;

    // 0x181532e34: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = t639;

    // 0x181532e3e: and ecx, edi
    *(bytes<0>*)<sym> = t640;

    // 0x181532e40: or ecx, r14d
    *(bytes<0>*)<sym> = t641;

    // 0x181532e45: cmp r11d, ebx
    *(bytes<0>*)<sym> = t642;

    // 0x181532e4c: add eax, edx
    *(bytes<0>*)<sym> = t643;

    // 0x181532e4e: neg eax
    *(bytes<0>*)<sym> = t644;

    // 0x181532e52: test eax, 0x7fffff
    *(bytes<0>*)<sym> = t645;

    // 0x181532e5a: and ebx, edx
    *(bytes<0>*)<sym> = t646;

    // 0x181532e5c: or ebx, edi
    *(bytes<0>*)<sym> = t647;

    // 0x181532e5e: add ebx, r13d
    *(bytes<0>*)<sym> = t648;

    // 0x181532e61: add esi, r9d
    *(bytes<0>*)<sym> = t649;

    // 0x181532e64: add esi, ecx
    *(bytes<0>*)<sym> = t650;

    // 0x181532e66: sub esi, ebx
    *(bytes<0>*)<sym> = t651;

    // 0x181532e8a: mov qword ptr [rbp - 0x1e0], r12
    *(uint8_t*)0x7fff001fec57 = t652;
    *(uint8_t*)0x7fff001fec56 = t653;
    *(uint8_t*)0x7fff001fec55 = t654;
    *(uint8_t*)0x7fff001fec54 = t655;
    *(uint8_t*)0x7fff001fec53 = t656;
    *(uint8_t*)0x7fff001fec52 = t657;
    *(uint8_t*)0x7fff001fec51 = t658;
    *(uint64_t*)0x7fff001fec50 = v10373;

    // 0x181532ecb: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181532ed5: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181532f06: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181532f0f: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181532f19: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533022: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10943;

    // 0x181533050: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533057: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533087: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153308e: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153309a: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815331a4: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11507;

    // 0x1815331d9: mov dword ptr [rbp - 0x120], ecx
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint8_t*)0x7fff001fed10 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x1815331ea: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v11605;

    // 0x1815331f8: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v10400;

    // 0x18153320c: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533211: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533222: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v11707;

    // 0x18153323e: mov dword ptr [rbp - 0x60], edi
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x181533258: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153326a: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533272: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533288: mov byte ptr [rbp - 0x14], al
    *(uint8_t*)0x7fff001fee1c = 0x0;

    // 0x181533381: mov dword ptr [rbp - 0x2c], edx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint32_t*)0x7fff001fee04 = 0x1;

    // 0x18153338a: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x18153339d: mov dword ptr [rbp - 0x48], edx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1815333ab: mov dword ptr [rbp - 0x11c], eax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x1815333b9: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v10409;

    // 0x1815333c0: mov dword ptr [rbp - 0x80], esi
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1815333d8: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815333df: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815333ee: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v12397;

    // 0x18153340a: mov dword ptr [rbp - 0x68], edx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x181533419: mov dword ptr [rbp - 0x70], edx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x181533429: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153342e: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153343c: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153354c: mov dword ptr [rbp - 0xa8], edx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x181533561: cmp r14b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533569: test r14b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533592: cmp r12b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533598: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815335a6: test r12b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153362e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533634: mov byte ptr [rbp - 0x12], bl
    *(uint8_t*)0x7fff001fee1e = 0x1;

    // 0x181533670: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533677: mov byte ptr [rbp - 0x13], r8b
    *(uint8_t*)0x7fff001fee1d = 0x1;

    // 0x1815336b6: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815336bc: mov byte ptr [rbp - 0x11], al
    *(uint8_t*)0x7fff001fee1f = 0x1;

    // 0x1815336c1: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint64_t*)0x7fff001fed28 = v13410;

    // 0x1815336e2: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1815336f2: mov dword ptr [rbp - 0x40], ecx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1815336fe: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533707: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533732: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533744: cmp cl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153374e: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815337e7: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v13736;

    // 0x181533865: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v14011;

    // 0x181533890: cmp al, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533897: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815338c7: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815338d1: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815338dd: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815339e9: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v14575;

    // 0x1815339fa: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533a03: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533a2f: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533a36: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533a44: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533acf: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533ad5: mov byte ptr [rbp - 0xe], bl
    *(uint8_t*)0x7fff001fee22 = 0x1;

    // 0x181533b11: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533b18: mov byte ptr [rbp - 0xf], r8b
    *(uint8_t*)0x7fff001fee21 = 0x1;

    // 0x181533b58: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533b5e: mov byte ptr [rbp - 0xd], al
    *(uint8_t*)0x7fff001fee23 = 0x1;

    // 0x181533b64: mov qword ptr [rbp - 0x148], r13
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0xc;
    *(uint8_t*)0x7fff001fecea = 0x9c;
    *(uint8_t*)0x7fff001fece9 = 0xa9;
    *(uint64_t*)0x7fff001fece8 = v15108;

    // 0x181533b96: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533b9d: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533bd0: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533bd7: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533be3: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533cef: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v15679;

    // 0x181533d19: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533d22: cmp al, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533d52: cmp cl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533d5c: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533d6a: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533e76: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v16245;

    // 0x181533e90: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v16286;

    // 0x181533ea9: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v16317;

    // 0x181533ebe: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x5a;
    *(uint8_t*)0x7fff001fec8a = 0xbf;
    *(uint8_t*)0x7fff001fec89 = 0xfb;
    *(uint64_t*)0x7fff001fec88 = v16354;

    // 0x181533ef9: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v13502;

    // 0x181533f0d: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533f19: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533f45: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533f55: cmp sil, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181533f5b: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181534066: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v16965;

    // 0x18153409b: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815340a2: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815340d1: cmp dil, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815340d8: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815340e6: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815341f3: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v17527;

    // 0x181534218: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint64_t*)0x7fff001fed68 = v17573;

    // 0x18153423a: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v15701;

    // 0x181534253: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v17658;

    // 0x181534261: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153426c: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153428f: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v17768;

    // 0x1815342a9: cmp r13b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815342af: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815342bd: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153436d: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v18069;

    // 0x1815343ad: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v18145;

    // 0x1815343e6: cmp al, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815343ec: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181534418: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153442a: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181534430: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815344b6: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815344bc: mov byte ptr [rbp - 0xc], bl
    *(uint8_t*)0x7fff001fee24 = 0x1;

    // 0x1815344f8: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815344ff: mov byte ptr [rbp - 0xb], r8b
    *(uint8_t*)0x7fff001fee25 = 0x1;

    // 0x18153453e: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181534544: mov byte ptr [rbp - 0xa], al
    *(uint8_t*)0x7fff001fee26 = 0x1;

    // 0x181534549: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x38;
    *(uint8_t*)0x7fff001fedea = 0x3e;
    *(uint8_t*)0x7fff001fede9 = 0x15;
    *(uint64_t*)0x7fff001fede8 = v18700;

    // 0x18153457f: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181534585: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815345af: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815345c0: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815345c6: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181534656: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v18998;

    // 0x181534707: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153470c: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153473c: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153474d: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181534753: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181534862: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v19807;

    // 0x181534882: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v19828;

    // 0x18153489a: mov dword ptr [rbp - 0x118], r9d
    *(uint8_t*)0x7fff001fed1b = 0x5a;
    *(uint8_t*)0x7fff001fed1a = 0xbf;
    *(uint8_t*)0x7fff001fed19 = 0xfb;
    *(uint8_t*)0x7fff001fed18 = 0x2;
    *(uint32_t*)0x7fff001fed18 = 0x5abffb02;

    // 0x1815348e1: mov dword ptr [rbp - 0x38], esi
    *(uint8_t*)0x7fff001fedfb = 0x5a;
    *(uint8_t*)0x7fff001fedfa = 0xbf;
    *(uint8_t*)0x7fff001fedf9 = 0xfc;
    *(uint32_t*)0x7fff001fedf8 = 0x5abffc01;

    // 0x1815348f5: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v19282;

    // 0x1815348ff: mov dword ptr [rbp - 0x114], edi
    *(uint8_t*)0x7fff001fed1f = 0x5a;
    *(uint8_t*)0x7fff001fed1e = 0xbf;
    *(uint8_t*)0x7fff001fed1d = 0xfb;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint32_t*)0x7fff001fed1c = 0x5abffb01;

    // 0x181534930: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v20087;

    // 0x181534952: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v19870;

    // 0x18153495f: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v20145;

    // 0x181534993: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v20209;

    // 0x181534a00: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v20053;

    // 0x181534a3d: mov dword ptr [rbp - 0x108], eax
    *(uint8_t*)0x7fff001fed2b = 0x38;
    *(uint8_t*)0x7fff001fed2a = 0x3e;
    *(uint8_t*)0x7fff001fed29 = 0x15;
    *(uint32_t*)0x7fff001fed28 = 0x383e1510;

    // 0x181534af3: mov dword ptr [rbp - 0xd0], eax
    *(uint8_t*)0x7fff001fed63 = 0xc;
    *(uint8_t*)0x7fff001fed62 = 0x9c;
    *(uint8_t*)0x7fff001fed61 = 0xa9;
    *(uint32_t*)0x7fff001fed60 = 0xc9ca901;

    // 0x181534b23: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v20884;

    // 0x181534b4b: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x5a;
    *(uint8_t*)0x7fff001feda2 = 0xbf;
    *(uint8_t*)0x7fff001feda1 = 0xfb;
    *(uint64_t*)0x7fff001feda0 = v20717;

    // 0x181534b6b: mov dword ptr [rbp - 0xc8], eax
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x1;

    // 0x181534b85: mov byte ptr [rbp - 9], bl
    *(uint8_t*)0x7fff001fee27 = 0x1;

    // 0x181534d30: cmp dil, cl
    *(bytes<0>*)<sym> = 0xff;

    // 0x181534d39: cmp al, cl
    *(bytes<0>*)<sym> = 0xff;

    // 0x181534d4e: cmp r9b, dl
    *(bytes<0>*)<sym> = 0xff;

    // 0x181534d54: cmp sil, dl
    *(bytes<0>*)<sym> = 0xff;

    // 0x181534d6b: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181534d76: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181534dfe: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t659;
    *(uint8_t*)0x7fff001fee2e = t660;
    *(uint8_t*)0x7fff001fee2d = t661;
    *(uint8_t*)0x7fff001fee2c = t662;
    *(uint8_t*)0x7fff001fee2b = t663;
    *(uint8_t*)0x7fff001fee2a = t664;
    *(uint8_t*)0x7fff001fee29 = t665;
    *(uint64_t*)0x7fff001fee28 = v22196;

    // 0x181534e79: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v22306;

    // 0x181534e80: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v22325;
```
