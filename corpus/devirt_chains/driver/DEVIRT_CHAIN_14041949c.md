# Devirtualized pseudocode — chain driver_14041949c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041949c` |
| seed | `0xb498247505f6d40a` |
| insns_emulated | `4000` |
| expected_insns | `1357` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x47dbee64c3509a25` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1285 |
| raw mem_writes | 6689 |
| stmts after lifting | 2954 |
| constant-only writes before fold | 1333 |
| constant-only writes after fold  | 1333 |
| byte-stores coalesced | 155 |
| stmts killed by DCE | 733 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.41 |

## Final register state (meta.final_regs)

```
   rax = 0x47dbee64c3508639
   rcx = 0x4dda793d4d66288d
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x7fff001ff078
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x47dbee64c3509a27
```

## CSE common sub-expressions

```
    t1 = (v2811 * v2796)
    t2 = (v2796 * v2830)
    t3 = (v2832 + v2836)
    t4 = (v3000 + v2992)
    t5 = (v2992 + v2049)
    t6 = (v2832 + v3420)
    t7 = (v3716 - v3712)
    t8 = (v3712 + v2813)
    t9 = concat(v3804, v3805, v3806, v3807, v3808, v3809, v3810, v3874)
   t10 = (v3890 >> 0x22)
   t11 = (v3877 + 0x1)
   t12 = (v3899 & v3751)
   t13 = zext<?>(v3932)
   t14 = (v3933 << 0x22)
   t15 = (v3941 | v3917)
   t16 = (v3420 - v4056)
   t17 = (v4072 - v4056)
   t18 = (v4082 - v4068)
   t19 = (v4068 + v4056)
   t20 = (v4058 + v4126)
   t21 = (v4084 + v4126)
   t22 = (v4146 - v4142)
   t23 = (v4113 + v4166)
   t24 = (v4174 + v4142)
   t25 = (v4826 ^ v4822)
   t26 = (v4828 * v4822)
   t27 = (v4839 >> 0x3c)
   t28 = (v4848 >> 0x20)
   t29 = (v4850 >> (zext<64>(extract<7:0>(v4841)) & 0x3f))
   t30 = (v4857 ^ v4835)
   t31 = (v4888 * v4822)
   t32 = (v4901 ^ v4899)
   t33 = (v4903 * v4899)
   t34 = (v4914 >> 0x3c)
   t35 = (v4923 >> 0x20)
   t36 = (v4925 >> (zext<64>(extract<7:0>(v4916)) & 0x3f))
   t37 = (v4932 ^ v4910)
   t38 = (v4939 * v4899)
   t39 = (v4895 ^ v4946)
   t40 = (v4959 ^ v4957)
   t41 = (v4961 * v4957)
   t42 = (v4972 >> 0x3c)
   t43 = (v4981 >> 0x20)
   t44 = (v4983 >> (zext<64>(extract<7:0>(v4974)) & 0x3f))
   t45 = (v4997 ^ v4950)
   t46 = (v4990 ^ v4968)
   t47 = (v5019 * v4957)
   t48 = (v5026 ^ v4946)
   t49 = (v5037 ^ v5030)
   t50 = (v5039 | v5006)
   t51 = concat(0x0, ((v5096 == 1) ? 0x1 : 0x0))
   t52 = (v4824 ^ v5100)
   t53 = (v5102 * v5100)
   t54 = (v5113 >> 0x3c)
   t55 = (v5122 >> 0x20)
   t56 = (v5124 >> (zext<64>(extract<7:0>(v5115)) & 0x3f))
   t57 = (v5131 ^ v5109)
   t58 = (v5138 * v5100)
   t59 = (v5145 ^ v4946)
   t60 = (v5156 ^ v5149)
   t61 = concat(0x0, ((v5170 == 1) ? 0x1 : 0x0))
   t62 = (v5191 ^ v5187)
   t63 = (v5193 * v5187)
   t64 = (v5204 >> 0x3c)
   t65 = (v5213 >> 0x20)
   t66 = (v5215 >> (zext<64>(extract<7:0>(v5206)) & 0x3f))
   t67 = zext<?>(v5229)
   t68 = (v5222 ^ v5200)
   t69 = (v5248 * v5187)
   t70 = (v5261 ^ v5259)
   t71 = (v5263 * v5259)
   t72 = (v5274 >> 0x3c)
   t73 = (v5283 >> 0x20)
   t74 = (v5285 >> (zext<64>(extract<7:0>(v5276)) & 0x3f))
   t75 = (v5292 ^ v5270)
   t76 = (v5299 * v5259)
   t77 = (v5255 ^ v5306)
   t78 = (v5319 ^ v5317)
   t79 = (v5323 * v5317)
   t80 = (v5334 >> 0x3c)
   t81 = (v5343 >> 0x20)
   t82 = (v5345 >> (zext<64>(extract<7:0>(v5336)) & 0x3f))
   t83 = (v5359 ^ v5310)
   t84 = (v5352 ^ v5330)
   t85 = (v5368 * v5317)
   t86 = (v5375 ^ v5306)
   t87 = (v5386 ^ v5379)
   t88 = (v5388 | v5361)
   t89 = (v5404 ^ v5402)
   t90 = (v5406 * v5402)
   t91 = (v5417 >> 0x3c)
   t92 = (v5426 >> 0x20)
   t93 = (v5428 >> (zext<64>(extract<7:0>(v5419)) & 0x3f))
   t94 = (v5435 ^ v5413)
   t95 = (v5442 * v5402)
   t96 = (v5449 ^ v5306)
   t97 = (v5460 ^ v5453)
   t98 = (v5469 | v3573)
   t99 = (v5076 * v5471)
  t100 = (v5502 - v5489)
  t101 = (v5462 | v5395)
  t102 = concat(0x0, ((v5541 == 1) ? 0x1 : 0x0))
  t103 = (v5549 ^ v5547)
  t104 = (v5551 * v5547)
  t105 = (v5562 >> 0x3c)
  t106 = (v5571 >> 0x20)
  t107 = (v5573 >> (zext<64>(extract<7:0>(v5564)) & 0x3f))
  t108 = zext<?>(v5604)
  t109 = (v5580 ^ v5558)
  t110 = (v5623 * v5547)
  t111 = (v5630 ^ v5306)
  t112 = (v5525 + v5489)
  t113 = (v5660 - v5652)
  t114 = (v5670 + v5662)
  t115 = (v5672 * v5605)
  t116 = (v5680 + v5652)
  t117 = (v5901 - v5684)
  t118 = (v6124 - v5684)
  t119 = (v6142 * v3105)
  t120 = (v6150 ^ v6148)
  t121 = (v6154 * v6148)
  t122 = (v6165 >> 0x3c)
  t123 = (v6174 >> 0x20)
  t124 = (v6176 >> (zext<64>(extract<7:0>(v6167)) & 0x3f))
  t125 = (v6190 + v6134)
  t126 = (v6183 ^ v6161)
  t127 = (v6200 * v6148)
  t128 = (v6213 ^ v6211)
  t129 = (v6217 * v6211)
  t130 = (v6228 >> 0x3c)
  t131 = (v6237 >> 0x20)
  t132 = (v6239 >> (zext<64>(extract<7:0>(v6230)) & 0x3f))
  t133 = (v6246 ^ v6224)
  t134 = (v6253 * v6211)
  t135 = (v6207 ^ v6260)
  t136 = (v6271 ^ v6264)
  t137 = (v6152 ^ v6280)
  t138 = (v6282 * v6280)
  t139 = (v6293 >> 0x3c)
  t140 = (v6302 >> 0x20)
  t141 = (v6304 >> (zext<64>(extract<7:0>(v6295)) & 0x3f))
  t142 = (v6311 ^ v6289)
  t143 = (v6318 * v6280)
  t144 = (v6325 ^ v6260)
  t145 = (v6338 ^ v6336)
  t146 = (v6353 * v6336)
  t147 = (v6364 >> 0x3c)
  t148 = (v6373 >> 0x20)
  t149 = (v6375 >> (zext<64>(extract<7:0>(v6366)) & 0x3f))
  t150 = (v6389 ^ v6329)
  t151 = (v6391 | v6273)
  t152 = (v6382 ^ v6360)
  t153 = (v6405 * v6336)
  t154 = (v6412 ^ v6260)
  t155 = (v6423 ^ v6416)
  t156 = (v6457 - v6449)
  t157 = (v6425 | v6398)
  t158 = concat(0x0, ((v6496 == 1) ? 0x1 : 0x0))
  t159 = (v6510 ^ v6508)
  t160 = (v6512 * v6508)
  t161 = (v6523 >> 0x3c)
  t162 = (v6532 >> 0x20)
  t163 = (v6534 >> (zext<64>(extract<7:0>(v6525)) & 0x3f))
  t164 = (v6541 ^ v6519)
  t165 = (v6566 * v6508)
  t166 = (v6573 ^ v6260)
  t167 = (v6595 - v5684)
  t168 = (v6629 + v6621)
  t169 = (v6449 + v3040)
  t170 = (v6655 + v6647)
  t171 = (v6724 * v6716)
  t172 = zext<?>(v6753)
  t173 = zext<?>(v6756)
  t174 = zext<?>(v6764)
  t175 = zext<?>(v6773)
  t176 = zext<?>(v6778)
  t177 = zext<?>(v6786)
  t178 = zext<?>(v6795)
  t179 = zext<?>(v6798)
  t180 = zext<?>(v6807)
  t181 = (v6815 >> 0x19)
  t182 = (v6824 >> 0x18)
  t183 = zext<?>(v6835)
  t184 = concat(0x0, ((v6852 == 1) ? 0x1 : 0x0))
  t185 = concat(0x0, (((~(v6869) & ~(v6873)) == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v6877)
  t187 = zext<?>(v6888)
  t188 = zext<?>(v6893)
  t189 = zext<?>(v6902)
  t190 = (v6903 << 0x19)
  t191 = (v6808 | v6913)
  t192 = zext<?>(v6927)
  t193 = zext<?>(v6935)
  t194 = (v6943 >> 0x32)
  t195 = (v6826 >> 0x31)
  t196 = zext<?>(v6959)
  t197 = concat(0x0, ((v6979 == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v6983)
  t199 = concat(0x0, ((v7000 == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v7008)
  t201 = concat(0x0, (((~(v7025) & ~(v7029)) == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v7039)
  t203 = zext<?>(v7047)
  t204 = concat(0x0, ((v7068 == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v7072)
  t206 = zext<?>(v7080)
  t207 = zext<?>(v7088)
  t208 = zext<?>(v7097)
  t209 = zext<?>(v7106)
  t210 = zext<?>(v7115)
  t211 = (v7116 << 0x32)
  t212 = (v6920 & v7131)
  t213 = (v7133 - v7140)
  t214 = (v7142 + v7124)
  t215 = zext<?>(v7185)
  t216 = (v6726 + v7158)
  t217 = (v6716 - v7204)
  t218 = (v7186 - v7140)
  t219 = (v7220 - v7158)
  t220 = (v7162 + v7140)
  t221 = (v7282 * v7264)
  t222 = (v7228 - v7284)
  t223 = (v7212 - v7284)
  t224 = (v7236 + v7284)
  t225 = (v7434 - v7035)
  t226 = (v7444 * v7436)
  t227 = (v7035 + v7446)
  t228 = (v7952 - v7974)
  t229 = (v7976 + v7967)
  t230 = (v7998 + v7994)
  t231 = (v7436 - v8000)
  t232 = (v8018 - v7974)
  t233 = (v7974 + v7994)
  t234 = (v8020 - v7994)
  t235 = (v8008 * v8044)
  t236 = (v8028 + v8046)
  t237 = (v8036 - v8046)
  t238 = (v8194 * v8179)
  t239 = (v8201 + v8167)
  t240 = (v8372 * v8374)
  t241 = (v8374 - v8365)
  t242 = (v8388 | v5605)
  t243 = (v8390 | v5471)
  t244 = (v8397 * v8380)
  t245 = (v8376 - v8365)
  t246 = (v8408 - v8404)
  t247 = (v8424 - v8404)
  t248 = (v8404 + v8365)
  t249 = zext<?>(v8485)
  t250 = zext<?>(v8488)
  t251 = zext<?>(v8499)
  t252 = zext<?>(v8511)
  t253 = zext<?>(v8520)
  t254 = zext<?>(v8537)
  t255 = zext<?>(v8540)
  t256 = concat(0x0, (((~(v8557) & ~(v8561)) == 1) ? 0x1 : 0x0))
  t257 = concat(0x0, ((v8600 == 0) ? 0x1 : 0x0))
  t258 = zext<?>(v8604)
  t259 = zext<?>(v8615)
  t260 = zext<?>(v8624)
  t261 = zext<?>(v8635)
  t262 = zext<?>(v8643)
  t263 = zext<?>(v8651)
  t264 = zext<?>(v8659)
  t265 = zext<?>(v8668)
  t266 = zext<?>(v8677)
  t267 = zext<?>(v8692)
  t268 = concat(extract<63:8>(v8521), (((~(v8702) & ~(v8706)) == 1) ? 0x1 : 0x0))
  t269 = concat(extract<63:8>(v8652), ((v8715 == 1) ? 0x1 : 0x0))
  t270 = concat(0x0, ((((~(v8557) & ~(v8561)) == 1) ? 0x1 : 0x0) & ((v8715 == 1) ? 0x1 : 0x0)))
  t271 = concat(0x0, (((((~(v8557) & ~(v8561)) == 1) ? 0x1 : 0x0) & ((v8715 == 1) ? 0x1 : 0x0)) | (((~(v8702) & ~(v8706)) == 1) ? 0x1 : 0x0)))
  t272 = concat(extract<63:8>(v8521), ((v8738 == 0) ? 0x1 : 0x0))
  t273 = concat(extract<63:8>(v8652), ((v8738 == 1) ? 0x1 : 0x0))
  t274 = concat(0x0, (((v8600 == 0) ? 0x1 : 0x0) & ((v8738 == 1) ? 0x1 : 0x0)))
  t275 = concat(0x0, ((((v8600 == 0) ? 0x1 : 0x0) & ((v8738 == 1) ? 0x1 : 0x0)) | ((v8738 == 0) ? 0x1 : 0x0)))
  t276 = concat(0x0, (((((v8600 == 0) ? 0x1 : 0x0) & ((v8738 == 1) ? 0x1 : 0x0)) | ((v8738 == 0) ? 0x1 : 0x0)) + extract<7:0>(v8692)))
  t277 = concat(0x0, ((((((~(v8557) & ~(v8561)) == 1) ? 0x1 : 0x0) & ((v8715 == 1) ? 0x1 : 0x0)) | (((~(v8702) & ~(v8706)) == 1) ? 0x1 : 0x0)) - (((((v8600 == 0) ? 0x1 : 0x0) & ((v8738 == 1) ? 0x1 : 0x0)) | ((v8738 == 0) ? 0x1 : 0x0)) + extract<7:0>(v8692))))
  t278 = zext<?>(v8783)
  t279 = zext<?>(v8786)
  t280 = zext<?>(v8794)
  t281 = zext<?>(v8802)
  t282 = (v8810 | v8812)
  t283 = (v8814 | v8821)
  t284 = (v8823 | v8830)
  t285 = (v8839 * v8841)
  t286 = (v8841 - v8803)
  t287 = (v8847 * v8832)
  t288 = (v8855 + v8803)
  t289 = (v8867 - v8859)
  t290 = (v8843 - v8859)
  t291 = (v8921 - v8365)
  t292 = (v8923 * v8832)
  t293 = (v8365 + v8931)
  t294 = (v8380 - v8931)
  t295 = (v8972 | v7246)
  t296 = -(v8994)
  t297 = (v8996 * v9004)
  t298 = (v9006 + v8994)
  t299 = -(v9010)
  t300 = (v9026 * v8979)
  t301 = (v9038 - v9034)
  t302 = (v9034 + v9010)
  t303 = (v9074 * v9076)
  t304 = (v9076 - v9082)
  t305 = (v9078 - v9082)
  t306 = (v9134 * v2796)
  t307 = (v9141 * v9145)
  t308 = (v9152 + v2813)
  t309 = (v9164 | v9145)
  t310 = (v9166 | v8830)
  t311 = (v9173 * v3002)
  t312 = (v9180 + v9186)
  t313 = (v9233 | v4999)
  t314 = (v9235 | v5039)
  t315 = concat(0x0, ((v9254 == 0) ? 0x1 : 0x0))
  t316 = (v9403 * v9396)
  t317 = (v9409 + v9405)
  t318 = (v9411 * v3183)
  t319 = (v9434 * v9004)
  t320 = (v9442 * v9004)
  t321 = (v9436 * v9448)
  t322 = (v9454 + v9450)
  t323 = (v9464 - v9456)
  t324 = (v9476 + v9466)
  t325 = (v9448 - v9450)
  t326 = (v9492 - v9488)
  t327 = (v9510 - v9474)
  t328 = (v9525 * v9500)
  t329 = (v9517 - v9488)
  t330 = (v9531 - v9527)
  t331 = (v9547 + v9539)
  t332 = (v9450 + v9186)
  t333 = (v9557 + v9488)
  t334 = (v9500 - v9527)
  t335 = (v9565 + v9527)
  t336 = (v9638 - v9636)
  t337 = (v9648 + v9640)
  t338 = (v9650 * v9658)
  t339 = (v9660 + v9636)
  t340 = (v9672 - v9664)
  t341 = (v9688 - v9664)
  t342 = (v9708 + v9706)
  t343 = (v9724 - v9664)
  t344 = (v9752 + v9750)
  t345 = (v9664 + v3040)
  t346 = (v9786 + v9778)
  t347 = (v9819 + v9444)
  t348 = (v9444 - v9829)
  t349 = (v9841 + v9833)
  t350 = (v9843 * v9658)
  t351 = (v9833 - v9851)
  t352 = (v9863 + v9855)
  t353 = (v9885 + v9877)
  t354 = (v9907 + v9899)
  t355 = (v9929 + v9921)
  t356 = (v9438 + v3118)
  t357 = (v9943 + v9829)
  t358 = (v9951 + v9851)
  t359 = (v9999 + v9991)
  t360 = (v10001 + v6669)
  t361 = (v10185 * v10183)
  t362 = (v10191 >> 0x20)
  t363 = (v10200 >> 0x3c)
  t364 = (v10193 >> (zext<64>(extract<7:0>(v10202)) & 0x3f))
  t365 = (v10209 ^ v10187)
  t366 = (v10216 * v10183)
  t367 = (v10223 ^ v10179)
  t368 = (v10247 * v10227)
  t369 = (v10253 ^ v10179)
  t370 = (v10255 ^ v10249)
  t371 = (v10227 * v10181)
  t372 = (v10273 - v10269)
  t373 = extract<63:56>(v2048)
  t374 = extract<55:48>(v2048)
  t375 = extract<47:40>(v2048)
  t376 = extract<39:32>(v2048)
  t377 = extract<31:24>(v2048)
  t378 = extract<23:16>(v2048)
  t379 = extract<15:8>(v2048)
  t380 = extract<63:56>(v2050)
  t381 = extract<55:48>(v2050)
  t382 = extract<47:40>(v2050)
  t383 = extract<39:32>(v2050)
  t384 = extract<31:24>(v2050)
  t385 = extract<23:16>(v2050)
  t386 = extract<15:8>(v2050)
  t387 = extract<63:56>(v2054)
  t388 = extract<55:48>(v2054)
  t389 = extract<47:40>(v2054)
  t390 = extract<39:32>(v2054)
  t391 = extract<31:24>(v2054)
  t392 = extract<23:16>(v2054)
  t393 = extract<15:8>(v2054)
  t394 = extract<63:56>(v2058)
  t395 = extract<55:48>(v2058)
  t396 = extract<47:40>(v2058)
  t397 = extract<39:32>(v2058)
  t398 = extract<31:24>(v2058)
  t399 = extract<23:16>(v2058)
  t400 = extract<15:8>(v2058)
  t401 = extract<63:56>(v2056)
  t402 = extract<55:48>(v2056)
  t403 = extract<47:40>(v2056)
  t404 = extract<39:32>(v2056)
  t405 = extract<31:24>(v2056)
  t406 = extract<23:16>(v2056)
  t407 = extract<15:8>(v2056)
  t408 = extract<63:56>(v2051)
  t409 = extract<55:48>(v2051)
  t410 = extract<47:40>(v2051)
  t411 = extract<39:32>(v2051)
  t412 = extract<31:24>(v2051)
  t413 = extract<23:16>(v2051)
  t414 = extract<15:8>(v2051)
  t415 = extract<63:56>(v2053)
  t416 = extract<55:48>(v2053)
  t417 = extract<47:40>(v2053)
  t418 = extract<39:32>(v2053)
  t419 = extract<31:24>(v2053)
  t420 = extract<23:16>(v2053)
  t421 = extract<15:8>(v2053)
  t422 = extract<63:56>(v2055)
  t423 = extract<55:48>(v2055)
  t424 = extract<47:40>(v2055)
  t425 = extract<39:32>(v2055)
  t426 = extract<31:24>(v2055)
  t427 = extract<23:16>(v2055)
  t428 = extract<15:8>(v2055)
  t429 = extract<63:56>(v2057)
  t430 = extract<55:48>(v2057)
  t431 = extract<47:40>(v2057)
  t432 = extract<39:32>(v2057)
  t433 = extract<31:24>(v2057)
  t434 = extract<23:16>(v2057)
  t435 = extract<15:8>(v2057)
  t436 = extract<63:56>(v2403)
  t437 = extract<55:48>(v2403)
  t438 = extract<47:40>(v2403)
  t439 = extract<39:32>(v2403)
  t440 = extract<31:24>(v2403)
  t441 = extract<23:16>(v2403)
  t442 = extract<15:8>(v2403)
  t443 = extract<63:56>(v2059)
  t444 = extract<55:48>(v2059)
  t445 = extract<47:40>(v2059)
  t446 = extract<39:32>(v2059)
  t447 = extract<31:24>(v2059)
  t448 = extract<23:16>(v2059)
  t449 = extract<15:8>(v2059)
  t450 = extract<63:56>(v2049)
  t451 = extract<55:48>(v2049)
  t452 = extract<47:40>(v2049)
  t453 = extract<39:32>(v2049)
  t454 = extract<31:24>(v2049)
  t455 = extract<23:16>(v2049)
  t456 = extract<15:8>(v2049)
  t457 = extract<63:56>(v2796)
  t458 = extract<55:48>(v2796)
  t459 = extract<47:40>(v2796)
  t460 = extract<39:32>(v2796)
  t461 = extract<31:24>(v2796)
  t462 = extract<23:16>(v2796)
  t463 = extract<15:8>(v2796)
  t464 = extract<63:56>(v2813)
  t465 = extract<55:48>(v2813)
  t466 = extract<47:40>(v2813)
  t467 = extract<39:32>(v2813)
  t468 = extract<31:24>(v2813)
  t469 = extract<23:16>(v2813)
  t470 = extract<15:8>(v2813)
  t471 = extract<63:56>(v2907)
  t472 = extract<55:48>(v2907)
  t473 = extract<47:40>(v2907)
  t474 = extract<39:32>(v2907)
  t475 = extract<31:24>(v2907)
  t476 = extract<23:16>(v2907)
  t477 = extract<15:8>(v2907)
  t478 = extract<63:56>(v3002)
  t479 = extract<55:48>(v3002)
  t480 = extract<47:40>(v3002)
  t481 = extract<39:32>(v3002)
  t482 = extract<31:24>(v3002)
  t483 = extract<23:16>(v3002)
  t484 = extract<15:8>(v3002)
  t485 = extract<63:56>(v3021)
  t486 = extract<55:48>(v3021)
  t487 = extract<47:40>(v3021)
  t488 = extract<39:32>(v3021)
  t489 = extract<31:24>(v3021)
  t490 = extract<23:16>(v3021)
  t491 = extract<15:8>(v3021)
  t492 = extract<63:56>(v3053)
  t493 = extract<55:48>(v3053)
  t494 = extract<47:40>(v3053)
  t495 = extract<39:32>(v3053)
  t496 = extract<31:24>(v3053)
  t497 = extract<23:16>(v3053)
  t498 = extract<15:8>(v3053)
  t499 = extract<63:56>(v3066)
  t500 = extract<55:48>(v3066)
  t501 = extract<47:40>(v3066)
  t502 = extract<39:32>(v3066)
  t503 = extract<31:24>(v3066)
  t504 = extract<23:16>(v3066)
  t505 = extract<15:8>(v3066)
  t506 = extract<63:56>(v3092)
  t507 = extract<55:48>(v3092)
  t508 = extract<47:40>(v3092)
  t509 = extract<39:32>(v3092)
  t510 = extract<31:24>(v3092)
  t511 = extract<23:16>(v3092)
  t512 = extract<15:8>(v3092)
  t513 = extract<63:56>(v3105)
  t514 = extract<55:48>(v3105)
  t515 = extract<47:40>(v3105)
  t516 = extract<39:32>(v3105)
  t517 = extract<31:24>(v3105)
  t518 = extract<23:16>(v3105)
  t519 = extract<15:8>(v3105)
  t520 = extract<63:56>(v3131)
  t521 = extract<55:48>(v3131)
  t522 = extract<47:40>(v3131)
  t523 = extract<39:32>(v3131)
  t524 = extract<31:24>(v3131)
  t525 = extract<23:16>(v3131)
  t526 = extract<15:8>(v3131)
  t527 = extract<63:56>(v3157)
  t528 = extract<55:48>(v3157)
  t529 = extract<47:40>(v3157)
  t530 = extract<39:32>(v3157)
  t531 = extract<31:24>(v3157)
  t532 = extract<23:16>(v3157)
  t533 = extract<15:8>(v3157)
  t534 = extract<63:56>(v3170)
  t535 = extract<55:48>(v3170)
  t536 = extract<47:40>(v3170)
  t537 = extract<39:32>(v3170)
  t538 = extract<31:24>(v3170)
  t539 = extract<23:16>(v3170)
  t540 = extract<15:8>(v3170)
  t541 = extract<63:56>(v3183)
  t542 = extract<55:48>(v3183)
  t543 = extract<47:40>(v3183)
  t544 = extract<39:32>(v3183)
  t545 = extract<31:24>(v3183)
  t546 = extract<23:16>(v3183)
  t547 = extract<15:8>(v3183)
  t548 = extract<63:56>(v3740)
  t549 = extract<55:48>(v3740)
  t550 = extract<47:40>(v3740)
  t551 = extract<39:32>(v3740)
  t552 = extract<31:24>(v3740)
  t553 = extract<23:16>(v3740)
  t554 = extract<15:8>(v3740)
  t555 = extract<63:56>(v3726)
  t556 = extract<55:48>(v3726)
  t557 = extract<47:40>(v3726)
  t558 = extract<39:32>(v3726)
  t559 = extract<31:24>(v3726)
  t560 = extract<23:16>(v3726)
  t561 = extract<15:8>(v3726)
  t562 = extract<63:56>(v3899)
  t563 = extract<55:48>(v3899)
  t564 = extract<47:40>(v3899)
  t565 = extract<39:32>(v3899)
  t566 = extract<31:24>(v3899)
  t567 = extract<23:16>(v3899)
  t568 = extract<15:8>(v3899)
  t569 = (v3917 - 0x1)
  t570 = (extract<31:0>(v3892) + zext<?>(v3926))
  t571 = extract<63:56>(v3948)
  t572 = extract<55:48>(v3948)
  t573 = extract<47:40>(v3948)
  t574 = extract<39:32>(v3948)
  t575 = extract<31:24>(v3948)
  t576 = extract<23:16>(v3948)
  t577 = extract<15:8>(v3948)
  t578 = extract<63:56>(v4094)
  t579 = extract<55:48>(v4094)
  t580 = extract<47:40>(v4094)
  t581 = extract<39:32>(v4094)
  t582 = extract<31:24>(v4094)
  t583 = extract<23:16>(v4094)
  t584 = extract<15:8>(v4094)
  t585 = extract<63:56>(v4182)
  t586 = extract<55:48>(v4182)
  t587 = extract<47:40>(v4182)
  t588 = extract<39:32>(v4182)
  t589 = extract<31:24>(v4182)
  t590 = extract<23:16>(v4182)
  t591 = extract<15:8>(v4182)
  t592 = extract<63:56>(v4345)
  t593 = extract<55:48>(v4345)
  t594 = extract<47:40>(v4345)
  t595 = extract<39:32>(v4345)
  t596 = extract<31:24>(v4345)
  t597 = extract<23:16>(v4345)
  t598 = extract<15:8>(v4345)
  t599 = extract<63:56>(v4360)
  t600 = extract<55:48>(v4360)
  t601 = extract<47:40>(v4360)
  t602 = extract<39:32>(v4360)
  t603 = extract<31:24>(v4360)
  t604 = extract<23:16>(v4360)
  t605 = extract<15:8>(v4360)
  t606 = extract<63:56>(v4999)
  t607 = extract<55:48>(v4999)
  t608 = extract<47:40>(v4999)
  t609 = extract<39:32>(v4999)
  t610 = extract<31:24>(v4999)
  t611 = extract<23:16>(v4999)
  t612 = extract<15:8>(v4999)
  t613 = extract<63:56>(v5039)
  t614 = extract<55:48>(v5039)
  t615 = extract<47:40>(v5039)
  t616 = extract<39:32>(v5039)
  t617 = extract<31:24>(v5039)
  t618 = extract<23:16>(v5039)
  t619 = extract<15:8>(v5039)
  t620 = extract<63:56>(v5165)
  t621 = extract<55:48>(v5165)
  t622 = extract<47:40>(v5165)
  t623 = extract<39:32>(v5165)
  t624 = extract<31:24>(v5165)
  t625 = extract<23:16>(v5165)
  t626 = extract<15:8>(v5165)
  t627 = (extract<31:0>(v5185) & extract<31:0>(v5098))
  t628 = extract<63:56>(v5230)
  t629 = extract<55:48>(v5230)
  t630 = extract<47:40>(v5230)
  t631 = extract<39:32>(v5230)
  t632 = extract<31:24>(v5229)
  t633 = extract<23:16>(v5229)
  t634 = extract<15:8>(v5229)
  t635 = extract<63:56>(v5471)
  t636 = extract<55:48>(v5471)
  t637 = extract<47:40>(v5471)
  t638 = extract<39:32>(v5471)
  t639 = extract<31:24>(v5471)
  t640 = extract<23:16>(v5471)
  t641 = extract<15:8>(v5471)
  t642 = extract<63:56>(v5587)
  t643 = extract<55:48>(v5587)
  t644 = extract<47:40>(v5587)
  t645 = extract<39:32>(v5587)
  t646 = extract<31:24>(v5587)
  t647 = extract<23:16>(v5587)
  t648 = extract<15:8>(v5587)
  t649 = (extract<31:0>(v5545) & 0x1)
  t650 = extract<63:56>(v5605)
  t651 = extract<55:48>(v5605)
  t652 = extract<47:40>(v5605)
  t653 = extract<39:32>(v5605)
  t654 = extract<31:24>(v5604)
  t655 = extract<23:16>(v5604)
  t656 = extract<15:8>(v5604)
  t657 = extract<63:56>(v5634)
  t658 = extract<55:48>(v5634)
  t659 = extract<47:40>(v5634)
  t660 = extract<39:32>(v5634)
  t661 = extract<31:24>(v5634)
  t662 = extract<23:16>(v5634)
  t663 = extract<15:8>(v5634)
  t664 = extract<63:56>(v6215)
  t665 = extract<55:48>(v6215)
  t666 = extract<47:40>(v6215)
  t667 = extract<39:32>(v6215)
  t668 = extract<31:24>(v6215)
  t669 = extract<23:16>(v6215)
  t670 = extract<15:8>(v6215)
  t671 = extract<63:56>(v6577)
  t672 = extract<55:48>(v6577)
  t673 = extract<47:40>(v6577)
  t674 = extract<39:32>(v6577)
  t675 = extract<31:24>(v6577)
  t676 = extract<23:16>(v6577)
  t677 = extract<15:8>(v6577)
  t678 = extract<63:56>(v6669)
  t679 = extract<55:48>(v6669)
  t680 = extract<47:40>(v6669)
  t681 = extract<39:32>(v6669)
  t682 = extract<31:24>(v6669)
  t683 = extract<23:16>(v6669)
  t684 = extract<15:8>(v6669)
  t685 = extract<63:56>(v6730)
  t686 = extract<55:48>(v6730)
  t687 = extract<47:40>(v6730)
  t688 = extract<39:32>(v6730)
  t689 = extract<31:24>(v6730)
  t690 = extract<23:16>(v6730)
  t691 = extract<15:8>(v6730)
  t692 = extract<31:0>(v6751)
  t693 = (v6753 & 0x19f035)
  t694 = (v6756 + v6756)
  t695 = extract<31:0>((v6751 + v6749))
  t696 = (v6773 & 0x1ffffff)
  t697 = -(v6764)
  t698 = extract<31:0>((v6751 + v6787))
  t699 = (v6795 + 0x19f035)
  t700 = (v6798 & 0x1ffffff)
  t701 = (extract<31:0>(v6828) & 0xb9469c)
  t702 = (v6778 - 0x19f035)
  t703 = (v6807 - v6778)
  t704 = (extract<31:0>(v6817) + extract<31:0>(v6858))
  t705 = extract<31:0>((v6878 + v6886))
  t706 = (v6888 - v6835)
  t707 = (v6893 - extract<31:0>(v6875))
  t708 = (v6888 & 0x1ffffff)
  t709 = (v6902 & 0x1ffffff)
  t710 = (extract<31:0>(v6952) & 0x3903)
  t711 = (v6877 & 0x1ffffff)
  t712 = (extract<31:0>(v6981) & extract<31:0>(v6858))
  t713 = (v6927 - 0x15ca34e)
  t714 = (extract<31:0>(v7006) | v6983)
  t715 = (v6935 - v6927)
  t716 = (v6835 | extract<31:0>(v6875))
  t717 = -(v7039)
  t718 = (v7047 & 0x1ffffff)
  t719 = (extract<31:0>(v7070) & extract<31:0>(v6875))
  t720 = (v7072 | extract<31:0>(v7037))
  t721 = (v7080 + v6959)
  t722 = (v7008 + extract<31:0>(v6945))
  t723 = (v7097 - v7088)
  t724 = (v7106 + 0x1c81)
  t725 = (extract<31:0>(v7183) >> 0x1)
  t726 = extract<63:56>(v7186)
  t727 = extract<55:48>(v7186)
  t728 = extract<47:40>(v7186)
  t729 = extract<39:32>(v7186)
  t730 = extract<31:24>(v7185)
  t731 = extract<23:16>(v7185)
  t732 = extract<15:8>(v7185)
  t733 = extract<63:56>(v7246)
  t734 = extract<55:48>(v7246)
  t735 = extract<47:40>(v7246)
  t736 = extract<39:32>(v7246)
  t737 = extract<63:56>(v7264)
  t738 = extract<55:48>(v7264)
  t739 = extract<47:40>(v7264)
  t740 = extract<39:32>(v7264)
  t741 = extract<63:56>(v7336)
  t742 = extract<55:48>(v7336)
  t743 = extract<47:40>(v7336)
  t744 = extract<39:32>(v7336)
  t745 = extract<31:24>(v7336)
  t746 = extract<23:16>(v7336)
  t747 = extract<15:8>(v7336)
  t748 = extract<63:56>(v7446)
  t749 = extract<55:48>(v7446)
  t750 = extract<47:40>(v7446)
  t751 = extract<39:32>(v7446)
  t752 = extract<31:24>(v7446)
  t753 = extract<23:16>(v7446)
  t754 = extract<15:8>(v7446)
  t755 = extract<63:56>(v7461)
  t756 = extract<55:48>(v7461)
  t757 = extract<47:40>(v7461)
  t758 = extract<39:32>(v7461)
  t759 = extract<31:24>(v7461)
  t760 = extract<23:16>(v7461)
  t761 = extract<15:8>(v7461)
  t762 = extract<63:56>(v8096)
  t763 = extract<55:48>(v8096)
  t764 = extract<47:40>(v8096)
  t765 = extract<39:32>(v8096)
  t766 = extract<31:24>(v8096)
  t767 = extract<23:16>(v8096)
  t768 = extract<15:8>(v8096)
  t769 = extract<63:56>(v8213)
  t770 = extract<55:48>(v8213)
  t771 = extract<47:40>(v8213)
  t772 = extract<39:32>(v8213)
  t773 = extract<31:24>(v8213)
  t774 = extract<23:16>(v8213)
  t775 = extract<15:8>(v8213)
  t776 = extract<31:0>(v8483)
  t777 = -(v8485)
  t778 = (v8488 & 0x1fff)
  t779 = (0x1000 - extract<31:0>(v8483))
  t780 = (v8511 & 0x1fff)
  t781 = (v8537 >> 0xd)
  t782 = (extract<15:0>(v8499) - extract<15:0>(v8520))
  t783 = extract<31:0>(v8563)
  t784 = (v8604 - v8540)
  t785 = (v8615 - extract<31:0>(v8602))
  t786 = (v8624 << 0xd)
  t787 = (v8635 | v8520)
  t788 = (v8624 & 0x1fff)
  t789 = (v8540 + extract<31:0>(v8602))
  t790 = -(v8659)
  t791 = (v8668 & 0x1fff)
  t792 = (extract<31:0>(v8483) >> 0x1a)
  t793 = (extract<15:0>(v8677) - extract<15:0>(v8651))
  t794 = (v8604 & 0x1fff)
  t795 = ((((((~(v8557) & ~(v8561)) == 1) ? 0x1 : 0x0) & ((v8715 == 1) ? 0x1 : 0x0)) | (((~(v8702) & ~(v8706)) == 1) ? 0x1 : 0x0)) - (((((v8600 == 0) ? 0x1 : 0x0) & ((v8738 == 1) ? 0x1 : 0x0)) | ((v8738 == 0) ? 0x1 : 0x0)) + extract<7:0>(v8692)))
  t796 = zext<?>(v8782)
  t797 = (v8783 << 0x1a)
  t798 = (v8643 & 0x3ffffff)
  t799 = (v8794 | v8786)
  t800 = extract<63:56>(v9258)
  t801 = extract<55:48>(v9258)
  t802 = extract<47:40>(v9258)
  t803 = extract<39:32>(v9258)
  t804 = extract<31:24>(v9258)
  t805 = extract<23:16>(v9258)
  t806 = extract<15:8>(v9258)
  t807 = extract<63:56>(v9271)
  t808 = extract<55:48>(v9271)
  t809 = extract<47:40>(v9271)
  t810 = extract<39:32>(v9271)
  t811 = extract<31:24>(v9271)
  t812 = extract<23:16>(v9271)
  t813 = extract<15:8>(v9271)
  t814 = extract<63:56>(v9284)
  t815 = extract<55:48>(v9284)
  t816 = extract<47:40>(v9284)
  t817 = extract<39:32>(v9284)
  t818 = extract<31:24>(v9284)
  t819 = extract<23:16>(v9284)
  t820 = extract<15:8>(v9284)
  t821 = extract<63:56>(v9297)
  t822 = extract<55:48>(v9297)
  t823 = extract<47:40>(v9297)
  t824 = extract<39:32>(v9297)
  t825 = extract<31:24>(v9297)
  t826 = extract<23:16>(v9297)
  t827 = extract<15:8>(v9297)
  t828 = extract<63:56>(v8475)
  t829 = extract<55:48>(v8475)
  t830 = extract<47:40>(v8475)
  t831 = extract<39:32>(v8475)
  t832 = extract<31:24>(v8475)
  t833 = extract<23:16>(v8475)
  t834 = extract<15:8>(v8475)
  t835 = extract<63:56>(v8913)
  t836 = extract<55:48>(v8913)
  t837 = extract<47:40>(v8913)
  t838 = extract<39:32>(v8913)
  t839 = extract<31:24>(v8913)
  t840 = extract<23:16>(v8913)
  t841 = extract<15:8>(v8913)
  t842 = extract<63:56>(v8955)
  t843 = extract<55:48>(v8955)
  t844 = extract<47:40>(v8955)
  t845 = extract<39:32>(v8955)
  t846 = extract<31:24>(v8955)
  t847 = extract<23:16>(v8955)
  t848 = extract<15:8>(v8955)
  t849 = extract<63:56>(v9066)
  t850 = extract<55:48>(v9066)
  t851 = extract<47:40>(v9066)
  t852 = extract<39:32>(v9066)
  t853 = extract<31:24>(v9066)
  t854 = extract<23:16>(v9066)
  t855 = extract<15:8>(v9066)
  t856 = extract<63:56>(v9124)
  t857 = extract<55:48>(v9124)
  t858 = extract<47:40>(v9124)
  t859 = extract<39:32>(v9124)
  t860 = extract<31:24>(v9124)
  t861 = extract<23:16>(v9124)
  t862 = extract<15:8>(v9124)
  t863 = extract<63:56>(v9156)
  t864 = extract<55:48>(v9156)
  t865 = extract<47:40>(v9156)
  t866 = extract<39:32>(v9156)
  t867 = extract<31:24>(v9156)
  t868 = extract<23:16>(v9156)
  t869 = extract<15:8>(v9156)
  t870 = extract<63:56>(v9213)
  t871 = extract<55:48>(v9213)
  t872 = extract<47:40>(v9213)
  t873 = extract<39:32>(v9213)
  t874 = extract<31:24>(v9213)
  t875 = extract<23:16>(v9213)
  t876 = extract<15:8>(v9213)
  t877 = extract<63:56>(v9419)
  t878 = extract<55:48>(v9419)
  t879 = extract<47:40>(v9419)
  t880 = extract<39:32>(v9419)
  t881 = extract<31:24>(v9419)
  t882 = extract<23:16>(v9419)
  t883 = extract<15:8>(v9419)
  t884 = extract<63:56>(v9617)
  t885 = extract<55:48>(v9617)
  t886 = extract<47:40>(v9617)
  t887 = extract<39:32>(v9617)
  t888 = extract<31:24>(v9617)
  t889 = extract<23:16>(v9617)
  t890 = extract<15:8>(v9617)
  t891 = extract<63:56>(v9800)
  t892 = extract<55:48>(v9800)
  t893 = extract<47:40>(v9800)
  t894 = extract<39:32>(v9800)
  t895 = extract<31:24>(v9800)
  t896 = extract<23:16>(v9800)
  t897 = extract<15:8>(v9800)
  t898 = extract<63:56>(v10055)
  t899 = extract<55:48>(v10055)
  t900 = extract<47:40>(v10055)
  t901 = extract<39:32>(v10055)
  t902 = extract<31:24>(v10055)
  t903 = extract<23:16>(v10055)
  t904 = extract<15:8>(v10055)
  t905 = extract<63:56>(v10063)
  t906 = extract<55:48>(v10063)
  t907 = extract<47:40>(v10063)
  t908 = extract<39:32>(v10063)
  t909 = extract<31:24>(v10063)
  t910 = extract<23:16>(v10063)
  t911 = extract<15:8>(v10063)
  t912 = extract<63:56>(v10095)
  t913 = extract<55:48>(v10095)
  t914 = extract<47:40>(v10095)
  t915 = extract<39:32>(v10095)
  t916 = extract<31:24>(v10095)
  t917 = extract<23:16>(v10095)
  t918 = extract<15:8>(v10095)
  t919 = extract<63:56>(v10093)
  t920 = extract<55:48>(v10093)
  t921 = extract<47:40>(v10093)
  t922 = extract<39:32>(v10093)
  t923 = extract<31:24>(v10093)
  t924 = extract<23:16>(v10093)
  t925 = extract<15:8>(v10093)
  t926 = extract<63:56>(v10049)
  t927 = extract<55:48>(v10049)
  t928 = extract<47:40>(v10049)
  t929 = extract<39:32>(v10049)
  t930 = extract<31:24>(v10049)
  t931 = extract<23:16>(v10049)
  t932 = extract<15:8>(v10049)
  t933 = extract<7:0>(v10275)
  t934 = (0x2 * extract<7:0>(v10275))
  t935 = (0x3 * extract<7:0>(v10275))
  t936 = (0x4 * extract<7:0>(v10275))
  t937 = (0x5 * extract<7:0>(v10275))
  t938 = (0x6 * extract<7:0>(v10275))
  t939 = (0x7 * extract<7:0>(v10275))
  t940 = (0x8 * extract<7:0>(v10275))
  t941 = (0x9 * extract<7:0>(v10275))
  t942 = (0xa * extract<7:0>(v10275))
  t943 = (0xb * extract<7:0>(v10275))
  t944 = (0xc * extract<7:0>(v10275))
  t945 = (0xd * extract<7:0>(v10275))
  t946 = (0xe * extract<7:0>(v10275))
  t947 = (0xf * extract<7:0>(v10275))
  t948 = (0x10 * extract<7:0>(v10275))
  t949 = (0x11 * extract<7:0>(v10275))
  t950 = (0x12 * extract<7:0>(v10275))
  t951 = (0x13 * extract<7:0>(v10275))
  t952 = (0x14 * extract<7:0>(v10275))
  t953 = (0x15 * extract<7:0>(v10275))
  t954 = (0x16 * extract<7:0>(v10275))
  t955 = (0x17 * extract<7:0>(v10275))
  t956 = (0x18 * extract<7:0>(v10275))
  t957 = (0x19 * extract<7:0>(v10275))
  t958 = (0x1a * extract<7:0>(v10275))
  t959 = (0x1b * extract<7:0>(v10275))
  t960 = (0x1c * extract<7:0>(v10275))
  t961 = (0x1d * extract<7:0>(v10275))
  t962 = (0x1e * extract<7:0>(v10275))
  t963 = (0x1f * extract<7:0>(v10275))
  t964 = (0x20 * extract<7:0>(v10275))
  t965 = (0x21 * extract<7:0>(v10275))
  t966 = (0x22 * extract<7:0>(v10275))
  t967 = (0x23 * extract<7:0>(v10275))
  t968 = (0x24 * extract<7:0>(v10275))
  t969 = (0x25 * extract<7:0>(v10275))
  t970 = (0x26 * extract<7:0>(v10275))
  t971 = (0x27 * extract<7:0>(v10275))
  t972 = (0x28 * extract<7:0>(v10275))
  t973 = (0x29 * extract<7:0>(v10275))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421c847e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140cb4933: mov rbp, rsp
    rbp = v2770;

    // 0x140cb493d: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140cb494e: mov r15, qword ptr [r12 + 0x120]
    r15 = v2057;

    // 0x140cb495d: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140cb496f: imul rax, r15
    rax = t1;

    // 0x140cb4973: mov rsi, rax
    rsi = v2813;

    // 0x140cb4987: imul r15, rax
    r15 = t2;

    // 0x140cb49a4: mov r10, rcx
    r10 = v2855;

    // 0x140cb49b4: mov rcx, rdi
    rcx = v2836;

    // 0x140cb49ce: lea r11, [r15 + rdi]
    r11 = t3;

    // 0x140cb49d6: mov rcx, r10
    rcx = v2857;

    // 0x140cb49dd: imul rdx, r10
    rdx = v2899;

    // 0x140cb49e7: imul rcx, r11
    rcx = v2907;

    // 0x140cb4a17: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x140cb4a1f: add rdi, rdx
    rdi = t4;

    // 0x140cb4a29: add rdx, qword ptr [r12 + 0x170]
    rdx = t5;

    // 0x140cb4a38: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x140cb4a43: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x140cb4a4c: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x140cb4a61: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140cb4a6d: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140cb4a7c: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140cb4a8b: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x140cb4a9a: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140cb4aa9: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x140cb4ab5: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x140cb4ac1: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x140cb4ade: mov rsi, r10
    rsi = v3196;

    // 0x140cb4ae1: xor rsi, rdx
    rsi = v3198;

    // 0x140cb4ae8: mov rcx, rsi
    rcx = v3209;

    // 0x140cb4aef: mov rdi, rsi
    rdi = v3209;

    // 0x140cb4b1f: mov rsi, r10
    rsi = v3196;

    // 0x140cb4b22: xor rsi, rdx
    rsi = v3264;

    // 0x140cb4b29: mov rcx, rsi
    rcx = v3275;

    // 0x140cb4b30: mov rax, rsi
    rax = v3275;

    // 0x140cb4b4e: mov rsi, r10
    rsi = v3196;

    // 0x140cb4b51: xor rsi, rdx
    rsi = v3322;

    // 0x140cb4b58: mov rcx, rsi
    rcx = v3333;

    // 0x140cb4b5f: mov r11, rsi
    r11 = v3333;

    // 0x140cb4b91: mov r11, rax
    r11 = v3402;

    // 0x140cb4ba8: mov r14, r13
    r14 = v3420;

    // 0x140cb4bc1: or r11, rcx
    r11 = v3364;

    // 0x140cb4bd9: mov rbx, r10
    rbx = v3196;

    // 0x140cb4bdc: xor rbx, r11
    rbx = v3480;

    // 0x140cb4be3: mov rcx, rbx
    rcx = v3491;

    // 0x140cb4bf1: mov r12, rbx
    r12 = v3491;

    // 0x140cb4bf8: shr r12, cl
    r12 = v3517;

    // 0x140cb4c2a: imul rcx, r11
    rcx = v3580;

    // 0x140cb4c3b: mov r12, qword ptr [rbp - 0x18]
    r12 = v2857;

    // 0x140cb4c3f: imul rax, r12
    rax = v3594;

    // 0x140cb4c4a: mov rax, r13
    rax = v3420;

    // 0x140cb4c4d: sub rax, r10
    rax = v3643;

    // 0x140cb4c50: imul rax, r11
    rax = v3645;

    // 0x140cb4c5b: mov rcx, rbx
    rcx = v3657;

    // 0x140cb4c5e: sub rcx, r10
    rcx = v3659;

    // 0x140cb4c64: add rax, r10
    rax = v3653;

    // 0x140cb4c67: imul rcx, r12
    rcx = v3669;

    // 0x140cb4c7d: add r15, r13
    r15 = t6;

    // 0x140cb4c80: imul r15, r11
    r15 = v3704;

    // 0x140cb4c84: mov rcx, qword ptr [rbp - 8]
    rcx = v2907;

    // 0x140cb4c88: sub rcx, r15
    rcx = t7;

    // 0x140cb4c8b: add r15, qword ptr [rbp - 0xe0]
    r15 = t8;

    // 0x140cb4c92: imul rcx, r12
    rcx = v3718;

    // 0x140cb4c96: mov rax, qword ptr [rcx + r15]
    rax = v3691;

    // 0x140cb4c9a: mov rsi, rcx
    rsi = v3734;

    // 0x140cb4cbd: or rax, rcx
    rax = v3753;

    // 0x140cb4cc0: mov rdi, rsi
    rdi = v3740;

    // 0x140cb4ccf: mov rcx, r13
    rcx = v3420;

    // 0x140cb4cd5: imul rcx, r11
    rcx = v3827;

    // 0x140cb4cd9: mov r8, r11
    r8 = v3573;

    // 0x140cb4cdc: mov rsi, rbx
    rsi = v3657;

    // 0x140cb4ce8: imul rsi, r12
    rsi = v3859;

    // 0x140cb4cec: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3157;

    // 0x140cb4cf3: mov rax, qword ptr [rdi + r15]
    rax = t9;

    // 0x140cb4cfe: mov rcx, rax
    rcx = v3877;

    // 0x140cb4d01: shr rcx, 0x22
    rcx = t10;

    // 0x140cb4d05: inc rax
    rax = t11;

    // 0x140cb4d0f: and rax, rdx
    rax = t12;

    // 0x140cb4d16: adc ecx, 0
    rcx = t13;

    // 0x140cb4d19: shl rcx, 0x22
    rcx = t14;

    // 0x140cb4d1d: or rcx, rax
    rcx = t15;

    // 0x140cb4d2e: mov rax, r10
    rax = v3196;

    // 0x140cb4d45: mov rdx, r10
    rdx = v3196;

    // 0x140cb4d56: or rdx, rcx
    rdx = v3999;

    // 0x140cb4d60: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3170;

    // 0x140cb4d64: sub r13, rcx
    r13 = t16;

    // 0x140cb4d67: mov rsi, r11
    rsi = v3573;

    // 0x140cb4d6a: imul rsi, r13
    rsi = v4058;

    // 0x140cb4d6e: mov rax, rbx
    rax = v3657;

    // 0x140cb4d71: sub rax, rcx
    rax = t17;

    // 0x140cb4d74: mov rdi, rax
    rdi = v4074;

    // 0x140cb4d77: mov rdx, rax
    rdx = v4074;

    // 0x140cb4d7a: sub rdi, rsi
    rdi = t18;

    // 0x140cb4d7d: add rsi, rcx
    rsi = t19;

    // 0x140cb4d84: mov rsi, rcx
    rsi = v4056;

    // 0x140cb4da1: add r13, rcx
    r13 = t20;

    // 0x140cb4da4: imul r13, r11
    r13 = v4134;

    // 0x140cb4da8: add rdx, rcx
    rdx = t21;

    // 0x140cb4dab: sub rdx, r13
    rdx = t22;

    // 0x140cb4dae: mov r15, rdx
    r15 = v4154;

    // 0x140cb4dbe: add rsi, r10
    rsi = t23;

    // 0x140cb4dc1: add rsi, r13
    rsi = t24;

    // 0x140cb4ded: imul r12, r11
    r12 = v4220;

    // 0x140cb4df1: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2870;

    // 0x140cb4dfb: mov r11, qword ptr [rbp - 0x70]
    r11 = v2792;

    // 0x140cb4e05: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2857;

    // 0x140cb4e09: imul rbx, rdx
    rbx = v4247;

    // 0x140cb4e1a: imul r14, r8
    r14 = v4298;

    // 0x140cb4e3e: imul rdi, rdx
    rdi = v4086;

    // 0x140cb4e46: imul r15, rdx
    r15 = v4162;

    // 0x140cb4e51: imul r12, rdx
    r12 = v4337;

    // 0x140cb4e55: mov r15, rdx
    r15 = v4273;

    // 0x140cb4eb2: sub r8, rcx
    r8 = v4487;

    // 0x140cb4ecf: add r10, rcx
    r10 = v4540;

    // 0x140cb4f03: imul rdx, r15
    rdx = v4595;

    // 0x140cb4f42: add rcx, r8
    rcx = v4660;

    // 0x140cb4f59: mov r12, r9
    r12 = v2809;

    // 0x140cb4f6f: mov r13, rdi
    r13 = v4468;

    // 0x140cb4f7c: imul rcx, rax
    rcx = v4712;

    // 0x140cb4f97: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3196;

    // 0x140cb4f9e: xor rsi, rdx
    rsi = v4773;

    // 0x140cb4fa5: mov rcx, rsi
    rcx = v4784;

    // 0x140cb4fac: mov rax, rsi
    rax = v4784;

    // 0x140cb4fb9: mov r9, rax
    r9 = v4813;

    // 0x140cb4fc6: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3877;

    // 0x140cb4fcd: mov r8, rsi
    r8 = v4824;

    // 0x140cb4fd0: xor r8, rdi
    r8 = t25;

    // 0x140cb4fd3: imul r8, rdi
    r8 = t26;

    // 0x140cb4fd7: mov rcx, r8
    rcx = v4835;

    // 0x140cb4fda: shr rcx, 0x3c
    rcx = t27;

    // 0x140cb4fde: mov rax, r8
    rax = v4835;

    // 0x140cb4fe1: shr rax, 0x20
    rax = t28;

    // 0x140cb4fe5: shr rax, cl
    rax = t29;

    // 0x140cb4ff0: mov r10, r9
    r10 = v4868;

    // 0x140cb4ffa: xor rax, r8
    rax = t30;

    // 0x140cb4ffd: imul rax, rdi
    rax = t31;

    // 0x140cb500b: mov r8, rsi
    r8 = v4824;

    // 0x140cb500e: xor r8, rdi
    r8 = t32;

    // 0x140cb5011: imul r8, rdi
    r8 = t33;

    // 0x140cb5015: mov rcx, r8
    rcx = v4910;

    // 0x140cb5018: shr rcx, 0x3c
    rcx = t34;

    // 0x140cb501c: mov rdx, r8
    rdx = v4910;

    // 0x140cb501f: shr rdx, 0x20
    rdx = t35;

    // 0x140cb5023: shr rdx, cl
    rdx = t36;

    // 0x140cb5026: xor rdx, r8
    rdx = t37;

    // 0x140cb5029: imul rdx, rdi
    rdx = t38;

    // 0x140cb502d: xor rax, rdx
    rax = t39;

    // 0x140cb503a: mov r8, rsi
    r8 = v4824;

    // 0x140cb503d: xor r8, rdi
    r8 = t40;

    // 0x140cb5040: imul r8, rdi
    r8 = t41;

    // 0x140cb5044: mov rcx, r8
    rcx = v4968;

    // 0x140cb5047: shr rcx, 0x3c
    rcx = t42;

    // 0x140cb504b: mov r9, r8
    r9 = v4968;

    // 0x140cb504e: shr r9, 0x20
    r9 = t43;

    // 0x140cb5052: shr r9, cl
    r9 = t44;

    // 0x140cb505f: xor rcx, rax
    rcx = t45;

    // 0x140cb5062: mov rbx, rcx
    rbx = v4999;

    // 0x140cb506c: xor r9, r8
    r9 = t46;

    // 0x140cb506f: imul r9, rdi
    r9 = t47;

    // 0x140cb5073: xor r9, rdx
    r9 = t48;

    // 0x140cb5080: xor rcx, r9
    rcx = t49;

    // 0x140cb508a: mov rax, qword ptr [rbp - 0x50]
    rax = v4505;

    // 0x140cb50a5: or rcx, rbx
    rcx = t50;

    // 0x140cb50a8: sete dil
    rdi = t51;

    // 0x140cb50b6: xor rsi, r8
    rsi = t52;

    // 0x140cb50b9: imul rsi, r8
    rsi = t53;

    // 0x140cb50bd: mov rcx, rsi
    rcx = v5109;

    // 0x140cb50c0: shr rcx, 0x3c
    rcx = t54;

    // 0x140cb50c4: mov r9, rsi
    r9 = v5109;

    // 0x140cb50c7: shr r9, 0x20
    r9 = t55;

    // 0x140cb50cb: shr r9, cl
    r9 = t56;

    // 0x140cb50ce: xor r9, rsi
    r9 = t57;

    // 0x140cb50d1: imul r9, r8
    r9 = t58;

    // 0x140cb50d5: xor r9, rdx
    r9 = t59;

    // 0x140cb50e4: xor rcx, r9
    rcx = t60;

    // 0x140cb50ee: sete dl
    rdx = t61;

    // 0x140cb50f1: mov r10, rdx
    r10 = v5183;

    // 0x140cb50fe: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3092;

    // 0x140cb5105: mov r8, r9
    r8 = v5189;

    // 0x140cb5108: xor r8, rdx
    r8 = t62;

    // 0x140cb510b: imul r8, rdx
    r8 = t63;

    // 0x140cb510f: mov rcx, r8
    rcx = v5200;

    // 0x140cb5112: shr rcx, 0x3c
    rcx = t64;

    // 0x140cb5116: mov rsi, r8
    rsi = v5200;

    // 0x140cb5119: shr rsi, 0x20
    rsi = t65;

    // 0x140cb511d: shr rsi, cl
    rsi = t66;

    // 0x140cb5120: and r10d, edi
    r10 = t67;

    // 0x140cb512a: xor rsi, r8
    rsi = t68;

    // 0x140cb512d: imul rsi, rdx
    rsi = t69;

    // 0x140cb513b: mov r8, r9
    r8 = v5189;

    // 0x140cb513e: xor r8, rdi
    r8 = t70;

    // 0x140cb5141: imul r8, rdi
    r8 = t71;

    // 0x140cb5145: mov rcx, r8
    rcx = v5270;

    // 0x140cb5148: shr rcx, 0x3c
    rcx = t72;

    // 0x140cb514c: mov rdx, r8
    rdx = v5270;

    // 0x140cb514f: shr rdx, 0x20
    rdx = t73;

    // 0x140cb5153: shr rdx, cl
    rdx = t74;

    // 0x140cb5156: xor rdx, r8
    rdx = t75;

    // 0x140cb5159: imul rdx, rdi
    rdx = t76;

    // 0x140cb515d: xor rsi, rdx
    rsi = t77;

    // 0x140cb516a: mov r8, r9
    r8 = v5189;

    // 0x140cb516d: mov r11, r9
    r11 = v5189;

    // 0x140cb5170: xor r8, rdi
    r8 = t78;

    // 0x140cb5173: imul r8, rdi
    r8 = t79;

    // 0x140cb5177: mov rcx, r8
    rcx = v5330;

    // 0x140cb517a: shr rcx, 0x3c
    rcx = t80;

    // 0x140cb517e: mov r9, r8
    r9 = v5330;

    // 0x140cb5181: shr r9, 0x20
    r9 = t81;

    // 0x140cb5185: shr r9, cl
    r9 = t82;

    // 0x140cb5192: xor rcx, rsi
    rcx = t83;

    // 0x140cb5195: xor r9, r8
    r9 = t84;

    // 0x140cb5198: imul r9, rdi
    r9 = t85;

    // 0x140cb519c: xor r9, rdx
    r9 = t86;

    // 0x140cb51a9: xor rdi, r9
    rdi = t87;

    // 0x140cb51ac: or rdi, rcx
    rdi = t88;

    // 0x140cb51b9: mov r8, r11
    r8 = v5321;

    // 0x140cb51bc: xor r8, rsi
    r8 = t89;

    // 0x140cb51bf: imul r8, rsi
    r8 = t90;

    // 0x140cb51c3: mov rcx, r8
    rcx = v5413;

    // 0x140cb51c6: shr rcx, 0x3c
    rcx = t91;

    // 0x140cb51ca: mov r9, r8
    r9 = v5413;

    // 0x140cb51cd: shr r9, 0x20
    r9 = t92;

    // 0x140cb51d1: shr r9, cl
    r9 = t93;

    // 0x140cb51d4: xor r9, r8
    r9 = t94;

    // 0x140cb51d7: imul r9, rsi
    r9 = t95;

    // 0x140cb51db: xor r9, rdx
    r9 = t96;

    // 0x140cb51e8: xor rcx, r9
    rcx = t97;

    // 0x140cb51eb: mov rsi, r10
    rsi = v5230;

    // 0x140cb51ee: or rsi, qword ptr [rbp - 0xd0]
    rsi = t98;

    // 0x140cb51f9: imul rax, rsi
    rax = t99;

    // 0x140cb520d: sub rsi, rax
    rsi = t100;

    // 0x140cb5218: imul rsi, r8
    rsi = v5504;

    // 0x140cb521f: or rcx, rdi
    rcx = t101;

    // 0x140cb5222: sete r8b
    r8 = t102;

    // 0x140cb5226: mov r9, r8
    r9 = v5543;

    // 0x140cb5233: mov r8, r11
    r8 = v5321;

    // 0x140cb5236: xor r8, rdi
    r8 = t103;

    // 0x140cb5239: imul r8, rdi
    r8 = t104;

    // 0x140cb523d: mov rcx, r8
    rcx = v5558;

    // 0x140cb5240: shr rcx, 0x3c
    rcx = t105;

    // 0x140cb5244: mov r10, r8
    r10 = v5558;

    // 0x140cb5247: shr r10, 0x20
    r10 = t106;

    // 0x140cb524b: shr r10, cl
    r10 = t107;

    // 0x140cb524e: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3948;

    // 0x140cb5255: mov r11, qword ptr [rbp - 0x48]
    r11 = v3726;

    // 0x140cb5259: mov rbx, qword ptr [rbp - 8]
    rbx = v3740;

    // 0x140cb5261: and r9d, r15d
    r9 = t108;

    // 0x140cb5268: xor r10, r8
    r10 = t109;

    // 0x140cb526b: imul r10, rdi
    r10 = t110;

    // 0x140cb526f: xor r10, rdx
    r10 = t111;

    // 0x140cb5279: add rsi, rax
    rsi = t112;

    // 0x140cb527c: mov rcx, r10
    rcx = v5634;

    // 0x140cb527f: sub rcx, rsi
    rcx = t113;

    // 0x140cb528c: add rax, rcx
    rax = t114;

    // 0x140cb528f: imul rax, r9
    rax = t115;

    // 0x140cb5293: add rax, rsi
    rax = t116;

    // 0x140cb52a0: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3144;

    // 0x140cb52a7: mov rdi, r15
    rdi = v5694;

    // 0x140cb52aa: xor rdi, rdx
    rdi = v5692;

    // 0x140cb52b1: mov rcx, rdi
    rcx = v5705;

    // 0x140cb52b8: mov rsi, rdi
    rsi = v5705;

    // 0x140cb52cc: mov r9, r15
    r9 = v5694;

    // 0x140cb52cf: xor r9, r8
    r9 = v5734;

    // 0x140cb52d6: mov rcx, r9
    rcx = v5745;

    // 0x140cb52dd: mov r10, r9
    r10 = v5745;

    // 0x140cb530f: mov r8, r15
    r8 = v5694;

    // 0x140cb5312: xor r8, rdx
    r8 = v5812;

    // 0x140cb5319: mov rcx, r8
    rcx = v5823;

    // 0x140cb5320: mov r9, r8
    r9 = v5823;

    // 0x140cb5348: mov r14, qword ptr [rbp - 0x80]
    r14 = v4410;

    // 0x140cb5359: sub rdx, rax
    rdx = t117;

    // 0x140cb5378: mov r8, r15
    r8 = v5694;

    // 0x140cb537b: xor r8, rdi
    r8 = v5937;

    // 0x140cb5382: mov rcx, r8
    rcx = v5948;

    // 0x140cb5389: mov r9, r8
    r9 = v5948;

    // 0x140cb539d: mov r10, qword ptr [rbp - 0x58]
    r10 = v3624;

    // 0x140cb53a1: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4038;

    // 0x140cb53d4: mov r14, rdi
    r14 = v6035;

    // 0x140cb53e5: mov r8, r15
    r8 = v5694;

    // 0x140cb53e8: xor r8, rdi
    r8 = v6055;

    // 0x140cb53ef: mov rcx, r8
    rcx = v6066;

    // 0x140cb53f6: mov r9, r8
    r9 = v6066;

    // 0x140cb5411: mov rdi, r9
    rdi = v6106;

    // 0x140cb5414: sub rdi, rax
    rdi = t118;

    // 0x140cb5417: sub rdi, rdx
    rdi = v6126;

    // 0x140cb5424: imul rcx, qword ptr [rbp - 0xe8]
    rcx = t119;

    // 0x140cb5436: mov r10, rcx
    r10 = v6144;

    // 0x140cb5439: mov r11, rcx
    r11 = v6144;

    // 0x140cb543c: xor r10, r8
    r10 = t120;

    // 0x140cb543f: imul r10, r8
    r10 = t121;

    // 0x140cb5443: mov rcx, r10
    rcx = v6161;

    // 0x140cb5446: shr rcx, 0x3c
    rcx = t122;

    // 0x140cb544a: mov r9, r10
    r9 = v6161;

    // 0x140cb544d: shr r9, 0x20
    r9 = t123;

    // 0x140cb5451: shr r9, cl
    r9 = t124;

    // 0x140cb545e: add rsi, rdi
    rsi = t125;

    // 0x140cb5461: xor r9, r10
    r9 = t126;

    // 0x140cb5464: imul r9, r8
    r9 = t127;

    // 0x140cb5472: mov r10, r11
    r10 = v6152;

    // 0x140cb5475: mov rbx, r11
    rbx = v6152;

    // 0x140cb5478: xor r10, r8
    r10 = t128;

    // 0x140cb547b: imul r10, r8
    r10 = t129;

    // 0x140cb547f: mov rcx, r10
    rcx = v6224;

    // 0x140cb5482: shr rcx, 0x3c
    rcx = t130;

    // 0x140cb5486: mov rdi, r10
    rdi = v6224;

    // 0x140cb5489: shr rdi, 0x20
    rdi = t131;

    // 0x140cb548d: shr rdi, cl
    rdi = t132;

    // 0x140cb5490: xor rdi, r10
    rdi = t133;

    // 0x140cb5493: imul rdi, r8
    rdi = t134;

    // 0x140cb5497: xor r9, rdi
    r9 = t135;

    // 0x140cb54a4: xor r8, r9
    r8 = t136;

    // 0x140cb54b1: xor r11, r10
    r11 = t137;

    // 0x140cb54b4: imul r11, r10
    r11 = t138;

    // 0x140cb54b8: mov rcx, r11
    rcx = v6289;

    // 0x140cb54bb: shr rcx, 0x3c
    rcx = t139;

    // 0x140cb54bf: mov r9, r11
    r9 = v6289;

    // 0x140cb54c2: shr r9, 0x20
    r9 = t140;

    // 0x140cb54c6: shr r9, cl
    r9 = t141;

    // 0x140cb54c9: xor r9, r11
    r9 = t142;

    // 0x140cb54cc: imul r9, r10
    r9 = t143;

    // 0x140cb54d0: xor r9, rdi
    r9 = t144;

    // 0x140cb54dd: mov r11, rbx
    r11 = v6215;

    // 0x140cb54e0: mov r15, rbx
    r15 = v6215;

    // 0x140cb54e7: xor r11, r10
    r11 = t145;

    // 0x140cb54ea: imul r11, r10
    r11 = t146;

    // 0x140cb54ee: mov rcx, r11
    rcx = v6360;

    // 0x140cb54f1: shr rcx, 0x3c
    rcx = t147;

    // 0x140cb54f5: mov rbx, r11
    rbx = v6360;

    // 0x140cb54f8: shr rbx, 0x20
    rbx = t148;

    // 0x140cb54fc: shr rbx, cl
    rbx = t149;

    // 0x140cb5509: xor rcx, r9
    rcx = t150;

    // 0x140cb550c: or rcx, r8
    rcx = t151;

    // 0x140cb550f: xor rbx, r11
    rbx = t152;

    // 0x140cb5512: imul rbx, r10
    rbx = t153;

    // 0x140cb5516: xor rbx, rdi
    rbx = t154;

    // 0x140cb5523: xor r8, rbx
    r8 = t155;

    // 0x140cb552d: mov r14, qword ptr [rbp - 0x90]
    r14 = v4468;

    // 0x140cb553b: add r9, rax
    r9 = v5684;

    // 0x140cb5548: sub r10, r9
    r10 = t156;

    // 0x140cb555a: or r8, rcx
    r8 = t157;

    // 0x140cb555d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4094;

    // 0x140cb5561: mov r8, qword ptr [rbp - 0x68]
    r8 = v4345;

    // 0x140cb556a: sete r11b
    r11 = t158;

    // 0x140cb556e: mov r13, r11
    r13 = v6504;

    // 0x140cb557b: mov rbx, r15
    rbx = v6340;

    // 0x140cb557e: xor rbx, r11
    rbx = t159;

    // 0x140cb5581: imul rbx, r11
    rbx = t160;

    // 0x140cb5585: mov rcx, rbx
    rcx = v6519;

    // 0x140cb5588: shr rcx, 0x3c
    rcx = t161;

    // 0x140cb558c: mov r8, rbx
    r8 = v6519;

    // 0x140cb558f: shr r8, 0x20
    r8 = t162;

    // 0x140cb5593: shr r8, cl
    r8 = t163;

    // 0x140cb559d: xor r8, rbx
    r8 = t164;

    // 0x140cb55a0: imul r8, r11
    r8 = t165;

    // 0x140cb55a4: xor r8, rdi
    r8 = t166;

    // 0x140cb55ae: mov rcx, r8
    rcx = v6577;

    // 0x140cb55b1: sub rcx, rax
    rcx = t167;

    // 0x140cb55b4: sub rcx, rdx
    rcx = v6597;

    // 0x140cb55b7: sub rcx, rsi
    rcx = v6605;

    // 0x140cb55ba: sub rcx, r10
    rcx = v6613;

    // 0x140cb55c7: add rax, rcx
    rax = t168;

    // 0x140cb55ca: add r9, qword ptr [rbp - 0xf0]
    r9 = t169;

    // 0x140cb55d1: add r9, r10
    r9 = v6639;

    // 0x140cb55de: add rcx, r9
    rcx = t170;

    // 0x140cb55e5: add rcx, rax
    rcx = v6657;

    // 0x140cb55ec: mov rax, qword ptr [rbp - 0x78]
    rax = v4700;

    // 0x140cb55fb: mov r8, qword ptr [rbp - 0x38]
    r8 = v3053;

    // 0x140cb55ff: sub r8, r12
    r8 = v6714;

    // 0x140cb5602: mov r10, qword ptr [rbp - 0x20]
    r10 = v5471;

    // 0x140cb5606: imul r10, r8
    r10 = t171;

    // 0x140cb560a: add r12, r10
    r12 = v6726;

    // 0x140cb5616: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3183;

    // 0x140cb561d: mov eax, edi
    rax = t172;

    // 0x140cb561f: and eax, ecx
    rax = t173;

    // 0x140cb5621: add eax, eax
    rax = t174;

    // 0x140cb5623: lea ebx, [rdi + rcx]
    rbx = t175;

    // 0x140cb562c: and ebx, r14d
    rbx = t176;

    // 0x140cb562f: neg eax
    rax = t177;

    // 0x140cb5631: lea edx, [rdi + rax]
    rdx = t178;

    // 0x140cb5634: add edx, 0x19f035
    rdx = t179;

    // 0x140cb563a: and edx, r14d
    rdx = t180;

    // 0x140cb563d: mov rsi, rdi
    rsi = v6751;

    // 0x140cb5640: shr rsi, 0x19
    rsi = t181;

    // 0x140cb5644: mov rax, rdi
    rax = v6751;

    // 0x140cb5647: mov r11, rdi
    r11 = v6751;

    // 0x140cb564a: shr rax, 0x18
    rax = t182;

    // 0x140cb564e: and eax, 0xb9469c
    rax = t183;

    // 0x140cb5657: setb dil
    rdi = t184;

    // 0x140cb565f: seta cl
    rcx = t185;

    // 0x140cb5662: add esi, edi
    rsi = t186;

    // 0x140cb566a: lea r9d, [rsi + r15]
    r9 = t187;

    // 0x140cb566e: mov ebx, r9d
    rbx = t187;

    // 0x140cb5671: sub r9d, eax
    r9 = t188;

    // 0x140cb5674: sub r9d, ecx
    r9 = t189;

    // 0x140cb5677: mov r12d, r9d
    r12 = t189;

    // 0x140cb567a: shl r9, 0x19
    r9 = t190;

    // 0x140cb567e: or rdx, r9
    rdx = t191;

    // 0x140cb5681: and ebx, r14d
    rbx = t192;

    // 0x140cb5684: and r12d, r14d
    r12 = t193;

    // 0x140cb5687: mov r9, r11
    r9 = v6826;

    // 0x140cb568a: shr r9, 0x32
    r9 = t194;

    // 0x140cb568e: shr r11, 0x31
    r11 = t195;

    // 0x140cb5692: and r11d, 0x3903
    r11 = t196;

    // 0x140cb56a2: sete r13b
    r13 = t197;

    // 0x140cb56a6: and r13d, edi
    r13 = t198;

    // 0x140cb56ae: setb sil
    rsi = t199;

    // 0x140cb56b2: or esi, r13d
    rsi = t200;

    // 0x140cb56ba: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4182;

    // 0x140cb56be: mov r15, qword ptr [rbp - 0x88]
    r15 = v4360;

    // 0x140cb56c5: mov r13, qword ptr [r15 + rbx]
    r13 = v5981;

    // 0x140cb56c9: seta dil
    rdi = t201;

    // 0x140cb56cd: or eax, ecx
    rax = t202;

    // 0x140cb56cf: neg eax
    rax = t203;

    // 0x140cb56d8: sete bl
    rbx = t204;

    // 0x140cb56db: and ebx, ecx
    rbx = t205;

    // 0x140cb56dd: or ebx, edi
    rbx = t206;

    // 0x140cb56df: add ebx, r11d
    rbx = t207;

    // 0x140cb56e2: add esi, r9d
    rsi = t208;

    // 0x140cb56e5: sub esi, ebx
    rsi = t209;

    // 0x140cb56e7: add esi, 0x1c81
    rsi = t210;

    // 0x140cb56ed: shl rsi, 0x32
    rsi = t211;

    // 0x140cb56fb: and rdx, rax
    rdx = t212;

    // 0x140cb56fe: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6730;

    // 0x140cb5702: sub rdx, rdi
    rdx = t213;

    // 0x140cb5705: add rdx, rsi
    rdx = t214;

    // 0x140cb5708: imul rdx, qword ptr [rbp - 0x30]
    rdx = v7150;

    // 0x140cb570d: mov rsi, rdx
    rsi = v7158;

    // 0x140cb5710: mov rax, qword ptr [rbp - 0x78]
    rax = v4700;

    // 0x140cb571c: mov rax, qword ptr [rbp - 0x60]
    rax = v3157;

    // 0x140cb5720: shr eax, cl
    rax = t215;

    // 0x140cb5729: add r10, rdx
    r10 = t216;

    // 0x140cb572c: sub r8, r10
    r8 = t217;

    // 0x140cb572f: sub rax, rdi
    rax = t218;

    // 0x140cb5732: sub rax, rdx
    rax = t219;

    // 0x140cb5735: add rsi, rdi
    rsi = t220;

    // 0x140cb5738: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6035;

    // 0x140cb573c: or rdx, qword ptr [rbp - 0x48]
    rdx = v5605;

    // 0x140cb5747: or rdx, qword ptr [rbp - 8]
    rdx = v7246;

    // 0x140cb574f: mov rcx, r8
    rcx = v7212;

    // 0x140cb5752: imul rcx, rdx
    rcx = t221;

    // 0x140cb5756: sub rax, rcx
    rax = t222;

    // 0x140cb5759: sub r8, rcx
    r8 = t223;

    // 0x140cb575c: add rsi, rcx
    rsi = t224;

    // 0x140cb5764: sub r8, rax
    r8 = v7296;

    // 0x140cb5767: add rsi, rax
    rsi = v7304;

    // 0x140cb576f: add rsi, r8
    rsi = v7324;

    // 0x140cb577b: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3144;

    // 0x140cb5782: mov rcx, rsi
    rcx = v7357;

    // 0x140cb5788: mov rax, rsi
    rax = v7357;

    // 0x140cb578b: mov r10, rsi
    r10 = v7357;

    // 0x140cb579c: mov rsi, rdx
    rsi = v7386;

    // 0x140cb57aa: mov rbx, r8
    rbx = v7399;

    // 0x140cb57b8: add rbx, r12
    rbx = v7412;

    // 0x140cb57bb: mov r9, rbx
    r9 = v7416;

    // 0x140cb57be: add rbx, rsi
    rbx = v7392;

    // 0x140cb57c1: mov r15, qword ptr [rbp - 0x40]
    r15 = v3066;

    // 0x140cb57c5: sub r15, r13
    r15 = t225;

    // 0x140cb57c8: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5471;

    // 0x140cb57cc: imul rsi, r15
    rsi = t226;

    // 0x140cb57d4: add r13, rsi
    r13 = t227;

    // 0x140cb5830: mov rcx, r10
    rcx = v7370;

    // 0x140cb5848: mov r8, rsi
    r8 = v7489;

    // 0x140cb588e: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4279;

    // 0x140cb5895: mov r9, qword ptr [rdx + rdi]
    r9 = v5981;

    // 0x140cb58c5: mov r8, qword ptr [rbp - 0x120]
    r8 = v4548;

    // 0x140cb58cc: mov r10, qword ptr [rbp - 0x110]
    r10 = v4672;

    // 0x140cb58d3: mov r12, qword ptr [rbp - 0x50]
    r12 = v5059;

    // 0x140cb5916: mov rax, qword ptr [rbp - 0x100]
    rax = v7461;

    // 0x140cb591d: sub r11, rax
    r11 = t228;

    // 0x140cb5920: add r11, rdx
    r11 = t229;

    // 0x140cb5923: mov r14, qword ptr [rbp - 0x30]
    r14 = v5512;

    // 0x140cb5927: imul r11, r14
    r11 = v7984;

    // 0x140cb592b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7446;

    // 0x140cb592f: add rcx, r11
    rcx = t230;

    // 0x140cb5932: sub r15, rcx
    r15 = t231;

    // 0x140cb5935: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3079;

    // 0x140cb593c: mov rcx, rdx
    rcx = v8016;

    // 0x140cb593f: sub rcx, rax
    rcx = t232;

    // 0x140cb5942: add rax, r11
    rax = t233;

    // 0x140cb5945: sub rcx, r11
    rcx = t234;

    // 0x140cb5948: mov r11, qword ptr [rbp - 0x10]
    r11 = v7264;

    // 0x140cb594c: imul r15, r11
    r15 = t235;

    // 0x140cb5950: add rax, r15
    rax = t236;

    // 0x140cb5953: sub rcx, r15
    rcx = t237;

    // 0x140cb5956: mov r10, qword ptr [rbp - 0x28]
    r10 = v6548;

    // 0x140cb595a: mov rsi, r10
    rsi = v8066;

    // 0x140cb595d: mov r8, qword ptr [rbp - 0x18]
    r8 = v6467;

    // 0x140cb5961: or rsi, r8
    rsi = v8070;

    // 0x140cb5968: mov rbx, rsi
    rbx = v8072;

    // 0x140cb5972: add rcx, rax
    rcx = v8050;

    // 0x140cb598b: mov rax, qword ptr [rbp - 0x70]
    rax = v2792;

    // 0x140cb5992: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3240;

    // 0x140cb5999: sub rax, rsi
    rax = v8137;

    // 0x140cb599c: mov rcx, rax
    rcx = v8147;

    // 0x140cb59ac: imul rax, r14
    rax = v8159;

    // 0x140cb59b0: sub rdx, rsi
    rdx = v8016;

    // 0x140cb59b6: or r11, r8
    r11 = v8044;

    // 0x140cb59b9: or r11, r10
    r11 = v8187;

    // 0x140cb59bc: imul r11, rdx
    r11 = t238;

    // 0x140cb59c0: add r11, rax
    r11 = t239;

    // 0x140cb59c3: add r11, rsi
    r11 = v8205;

    // 0x140cb59d3: add rcx, rcx
    rcx = v8234;

    // 0x140cb59df: mov rsi, rax
    rsi = v8251;

    // 0x140cb59e2: sub rax, rcx
    rax = v8251;

    // 0x140cb59f5: mov rdi, r9
    rdi = v7769;

    // 0x140cb5a31: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3092;

    // 0x140cb5a38: imul rax, r11
    rax = t240;

    // 0x140cb5a3c: sub r11, rdi
    r11 = t241;

    // 0x140cb5a3f: mov rcx, r14
    rcx = v7992;

    // 0x140cb5a42: or rcx, qword ptr [rbp - 0x48]
    rcx = t242;

    // 0x140cb5a46: or rcx, qword ptr [rbp - 0x20]
    rcx = t243;

    // 0x140cb5a4a: imul rcx, r11
    rcx = t244;

    // 0x140cb5a4e: sub rax, rdi
    rax = t245;

    // 0x140cb5a51: sub rax, rcx
    rax = t246;

    // 0x140cb5a54: mov r13, r11
    r13 = v8380;

    // 0x140cb5a57: sub r13, rcx
    r13 = t247;

    // 0x140cb5a5a: add rcx, rdi
    rcx = t248;

    // 0x140cb5a62: add rcx, rax
    rcx = v8434;

    // 0x140cb5a65: sub r13, rax
    r13 = v8426;

    // 0x140cb5a68: mov rax, rbx
    rax = v8083;

    // 0x140cb5a6b: or rax, qword ptr [rbp - 0x58]
    rax = v6035;

    // 0x140cb5a73: add r13, rcx
    r13 = v8446;

    // 0x140cb5a76: mov r15, qword ptr [rbp - 0x150]
    r15 = v3899;

    // 0x140cb5a7d: mov eax, r15d
    rax = t249;

    // 0x140cb5a80: neg eax
    rax = t250;

    // 0x140cb5a88: and eax, r14d
    rax = t251;

    // 0x140cb5a8b: mov r8, qword ptr [rbp - 0x148]
    r8 = v3986;

    // 0x140cb5a95: sub edx, r15d
    rdx = t252;

    // 0x140cb5a98: and edx, r14d
    rdx = t253;

    // 0x140cb5aa2: mov r10d, r15d
    r10 = t254;

    // 0x140cb5aa5: shr r10d, 0xd
    r10 = t255;

    // 0x140cb5aae: seta cl
    rcx = t256;

    // 0x140cb5abb: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4754;

    // 0x140cb5acc: setne r9b
    r9 = t257;

    // 0x140cb5ad0: add r12d, ecx
    r12 = t258;

    // 0x140cb5ad3: mov eax, r12d
    rax = t258;

    // 0x140cb5ad6: sub eax, r10d
    rax = t259;

    // 0x140cb5ad9: sub eax, r9d
    rax = t260;

    // 0x140cb5adc: mov esi, eax
    rsi = t260;

    // 0x140cb5ade: shl eax, 0xd
    rax = t261;

    // 0x140cb5ae1: or eax, edx
    rax = t262;

    // 0x140cb5ae3: and esi, r14d
    rsi = t263;

    // 0x140cb5ae6: add r10d, r9d
    r10 = t264;

    // 0x140cb5ae9: neg r10d
    r10 = t265;

    // 0x140cb5aec: and r10d, r14d
    r10 = t266;

    // 0x140cb5af3: shr r15d, 0x1a
    r15 = t267;

    // 0x140cb5afb: seta dl
    rdx = t268;

    // 0x140cb5b05: sete sil
    rsi = t269;

    // 0x140cb5b09: and cl, sil
    rcx = t270;

    // 0x140cb5b0c: or cl, dl
    rcx = t271;

    // 0x140cb5b11: setne dl
    rdx = t272;

    // 0x140cb5b14: sete sil
    rsi = t273;

    // 0x140cb5b18: and r9b, sil
    r9 = t274;

    // 0x140cb5b1b: or r9b, dl
    r9 = t275;

    // 0x140cb5b1e: add r9b, r15b
    r9 = t276;

    // 0x140cb5b21: add cl, r8b
    rcx = t271;

    // 0x140cb5b24: sub cl, r9b
    rcx = t277;

    // 0x140cb5b27: movzx ecx, cl
    rcx = t278;

    // 0x140cb5b2a: shl ecx, 0x1a
    rcx = t279;

    // 0x140cb5b2d: and eax, 0x3ffffff
    rax = t280;

    // 0x140cb5b32: or eax, ecx
    rax = t281;

    // 0x140cb5b34: mov r9, qword ptr [rbp - 0x10]
    r9 = v7264;

    // 0x140cb5b38: mov r8, qword ptr [rbp - 0x30]
    r8 = v5512;

    // 0x140cb5b3c: or r9, r8
    r9 = t282;

    // 0x140cb5b3f: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3573;

    // 0x140cb5b46: or r9, r12
    r9 = t283;

    // 0x140cb5b49: mov r15, qword ptr [rbp - 0x118]
    r15 = v5230;

    // 0x140cb5b50: or r9, r15
    r9 = t284;

    // 0x140cb5b5d: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3105;

    // 0x140cb5b64: imul rcx, rdx
    rcx = t285;

    // 0x140cb5b68: sub rdx, rax
    rdx = t286;

    // 0x140cb5b6b: imul rdx, r9
    rdx = t287;

    // 0x140cb5b6f: add rdx, rax
    rdx = t288;

    // 0x140cb5b72: mov rax, qword ptr [rbp - 0x80]
    rax = v6215;

    // 0x140cb5b76: sub rax, rdx
    rax = t289;

    // 0x140cb5b79: mov r14, qword ptr [rbp - 0x18]
    r14 = v6467;

    // 0x140cb5b81: sub rcx, rdx
    rcx = t290;

    // 0x140cb5b84: add rdx, rax
    rdx = v8859;

    // 0x140cb5b87: sub rcx, rax
    rcx = v8883;

    // 0x140cb5b8a: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6548;

    // 0x140cb5b92: add rcx, rdx
    rcx = v8891;

    // 0x140cb5b95: mov rax, qword ptr [rbp - 0x170]
    rax = v3131;

    // 0x140cb5b9c: sub rax, rdi
    rax = t291;

    // 0x140cb5b9f: imul rax, r9
    rax = t292;

    // 0x140cb5ba3: add rdi, rax
    rdi = t293;

    // 0x140cb5ba6: sub r11, rax
    r11 = t294;

    // 0x140cb5bb1: add r11, rdi
    r11 = v8935;

    // 0x140cb5bb4: mov r10, qword ptr [rbp - 8]
    r10 = v5911;

    // 0x140cb5bb8: or r10, r14
    r10 = v8877;

    // 0x140cb5bbb: or r10, r8
    r10 = v8812;

    // 0x140cb5bbe: or r10, qword ptr [rbp - 0x108]
    r10 = t295;

    // 0x140cb5bcf: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3144;

    // 0x140cb5bda: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3948;

    // 0x140cb5be1: sub rax, rdx
    rax = t296;

    // 0x140cb5be4: mov r8, qword ptr [rbp - 0x20]
    r8 = v5471;

    // 0x140cb5be8: imul rax, r8
    rax = t297;

    // 0x140cb5bec: add rax, rdx
    rax = t298;

    // 0x140cb5bf9: mov rdx, rdi
    rdx = v8988;

    // 0x140cb5c00: sub rdx, rax
    rdx = t299;

    // 0x140cb5c03: imul rdx, r10
    rdx = t300;

    // 0x140cb5c07: sub rsi, rax
    rsi = t299;

    // 0x140cb5c0a: sub rsi, rdx
    rsi = t301;

    // 0x140cb5c0d: add rdx, rax
    rdx = t302;

    // 0x140cb5c14: add rdx, rsi
    rdx = v9054;

    // 0x140cb5c21: mov rax, qword ptr [rbp - 0x88]
    rax = v7186;

    // 0x140cb5c28: imul r9, rax
    r9 = t303;

    // 0x140cb5c2c: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3157;

    // 0x140cb5c30: sub rax, rsi
    rax = t304;

    // 0x140cb5c37: sub r9, rsi
    r9 = t305;

    // 0x140cb5c3a: add rsi, rax
    rsi = v9082;

    // 0x140cb5c3d: sub r9, rax
    r9 = v9096;

    // 0x140cb5c44: add r9, rsi
    r9 = v9104;

    // 0x140cb5c54: imul r14, qword ptr [rbp - 0x198]
    r14 = t306;

    // 0x140cb5c5c: or r10, rbx
    r10 = v8979;

    // 0x140cb5c5f: imul r14, r10
    r14 = t307;

    // 0x140cb5c63: add r14, qword ptr [rbp - 0xe0]
    r14 = t308;

    // 0x140cb5c6a: mov rsi, r12
    rsi = v8821;

    // 0x140cb5c6d: or rsi, r10
    rsi = t309;

    // 0x140cb5c70: or rsi, r15
    rsi = t310;

    // 0x140cb5c73: imul rsi, qword ptr [rbp - 0x188]
    rsi = t311;

    // 0x140cb5c90: add rsi, rax
    rsi = t312;

    // 0x140cb5c93: mov rax, rsi
    rax = v9205;

    // 0x140cb5c98: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3551;

    // 0x140cb5c9f: or rsi, qword ptr [rbp - 0x180]
    rsi = v3460;

    // 0x140cb5caa: mov r15, qword ptr [rbp - 0x130]
    r15 = v5165;

    // 0x140cb5cb1: or r15, qword ptr [rbp - 0x138]
    r15 = t313;

    // 0x140cb5cba: or r15, qword ptr [rbp - 0x140]
    r15 = t314;

    // 0x140cb5cc1: mov r12, qword ptr [rbp - 0x178]
    r12 = v2673;

    // 0x140cb5cc8: mov r15, qword ptr [rbp - 0x68]
    r15 = v6669;

    // 0x140cb5cd0: mov r15, qword ptr [rbp - 0x38]
    r15 = v7336;

    // 0x140cb5cd9: mov rbx, qword ptr [rbp - 0x40]
    rbx = v8096;

    // 0x140cb5ce2: mov r15, qword ptr [rbp - 0x70]
    r15 = v8213;

    // 0x140cb5d20: setne sil
    rsi = t315;

    // 0x140cb5d26: or rdi, r10
    rdi = v9145;

    // 0x140cb5d33: imul rcx, rdi
    rcx = t316;

    // 0x140cb5d41: add rdx, rcx
    rdx = t317;

    // 0x140cb5d44: imul rdx, qword ptr [rbp - 0xc8]
    rdx = t318;

    // 0x140cb5d5e: mov rsi, r8
    rsi = v9004;

    // 0x140cb5d61: imul rcx, r8
    rcx = t319;

    // 0x140cb5d6f: imul rdx, r8
    rdx = t320;

    // 0x140cb5d73: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v3021;

    // 0x140cb5d7a: imul rsi, r10
    rsi = t321;

    // 0x140cb5d7e: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v2959;

    // 0x140cb5d85: add rdi, rsi
    rdi = t322;

    // 0x140cb5d88: mov rax, qword ptr [rbp - 0x50]
    rax = v8117;

    // 0x140cb5d8c: sub rax, rdi
    rax = t323;

    // 0x140cb5d8f: mov r9, rdi
    r9 = v9456;

    // 0x140cb5d9c: add rdi, rax
    rdi = t324;

    // 0x140cb5d9f: mov r14, qword ptr [rbp - 0x30]
    r14 = v5512;

    // 0x140cb5da3: imul rdi, r14
    rdi = v9478;

    // 0x140cb5da7: sub r10, rsi
    r10 = t325;

    // 0x140cb5daa: sub r10, rdi
    r10 = t326;

    // 0x140cb5dbb: sub r8, r9
    r8 = t327;

    // 0x140cb5dbe: mov rax, qword ptr [rbp - 0x10]
    rax = v7264;

    // 0x140cb5dc2: imul rax, r10
    rax = t328;

    // 0x140cb5dc6: sub r8, rdi
    r8 = t329;

    // 0x140cb5dc9: sub r8, rax
    r8 = t330;

    // 0x140cb5dd6: add r9, r8
    r9 = t331;

    // 0x140cb5dd9: add rsi, qword ptr [rbp - 0x60]
    rsi = t332;

    // 0x140cb5ddd: add rsi, rdi
    rsi = t333;

    // 0x140cb5de0: sub r10, rax
    r10 = t334;

    // 0x140cb5de3: add rsi, rax
    rsi = t335;

    // 0x140cb5de6: mov r15, qword ptr [rbp - 0x18]
    r15 = v6467;

    // 0x140cb5dee: sub r10, r9
    r10 = v9573;

    // 0x140cb5df1: add rsi, r9
    rsi = v9581;

    // 0x140cb5df4: mov r13, qword ptr [rbp - 0x28]
    r13 = v6548;

    // 0x140cb5dfc: add rsi, r10
    rsi = v9603;

    // 0x140cb5e07: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4868;

    // 0x140cb5e0e: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5634;

    // 0x140cb5e15: sub rdi, rsi
    rdi = t336;

    // 0x140cb5e22: add rax, rdi
    rax = t337;

    // 0x140cb5e25: mov r9, qword ptr [rbp - 0x48]
    r9 = v5605;

    // 0x140cb5e29: imul rax, r9
    rax = t338;

    // 0x140cb5e2d: add rax, rsi
    rax = t339;

    // 0x140cb5e3a: sub rsi, rax
    rsi = t340;

    // 0x140cb5e3d: mov r10, qword ptr [rbp - 8]
    r10 = v5911;

    // 0x140cb5e45: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v6106;

    // 0x140cb5e4c: sub rdi, rax
    rdi = t341;

    // 0x140cb5e4f: sub rdi, rsi
    rdi = v9690;

    // 0x140cb5e52: mov r8, rdi
    r8 = v9698;

    // 0x140cb5e5f: add rdi, r8
    rdi = t342;

    // 0x140cb5e62: mov r11, qword ptr [rbp - 0x58]
    r11 = v6035;

    // 0x140cb5e6a: mov r8, qword ptr [rbp - 0x90]
    r8 = v6577;

    // 0x140cb5e71: sub r8, rax
    r8 = t343;

    // 0x140cb5e74: sub r8, rsi
    r8 = v9726;

    // 0x140cb5e77: sub r8, rdi
    r8 = v9734;

    // 0x140cb5e7a: mov rbx, r8
    rbx = v9742;

    // 0x140cb5e87: add r8, rbx
    r8 = t344;

    // 0x140cb5e8a: add rax, qword ptr [rbp - 0xf0]
    rax = t345;

    // 0x140cb5e91: add rax, rsi
    rax = v9762;

    // 0x140cb5e94: add rax, rdi
    rax = v9770;

    // 0x140cb5ea1: add rsi, rax
    rsi = t346;

    // 0x140cb5ea8: add rsi, r8
    rsi = v9788;

    // 0x140cb5ebd: add rax, rdx
    rax = t347;

    // 0x140cb5ec0: imul rax, r14
    rax = v9821;

    // 0x140cb5ec4: sub rdx, rax
    rdx = t348;

    // 0x140cb5ed1: add rsi, rdx
    rsi = t349;

    // 0x140cb5ed4: imul rsi, r9
    rsi = t350;

    // 0x140cb5ed8: sub rdx, rsi
    rdx = t351;

    // 0x140cb5ee5: add rdi, rdx
    rdi = t352;

    // 0x140cb5eec: sub rdx, rdi
    rdx = v9855;

    // 0x140cb5ef9: add r8, rdx
    r8 = t353;

    // 0x140cb5f00: sub rdx, r8
    rdx = v9877;

    // 0x140cb5f0d: add r9, rdx
    r9 = t354;

    // 0x140cb5f14: sub rdx, r9
    rdx = v9899;

    // 0x140cb5f21: add r10, rdx
    r10 = t355;

    // 0x140cb5f28: add rcx, qword ptr [rbp - 0xf8]
    rcx = t356;

    // 0x140cb5f2f: add rcx, rax
    rcx = t357;

    // 0x140cb5f32: add rcx, rsi
    rcx = t358;

    // 0x140cb5f35: add rcx, rdi
    rcx = v9959;

    // 0x140cb5f38: add rcx, r8
    rcx = v9967;

    // 0x140cb5f3b: add rcx, r9
    rcx = v9975;

    // 0x140cb5f3e: add rcx, r10
    rcx = v9983;

    // 0x140cb5f4b: add rax, rcx
    rax = t359;

    // 0x140cb5f4e: add rax, qword ptr [rbp - 0x68]
    rax = t360;

    // 0x140cb5f59: pop rbp
    rbp = v2057;

    // 0x1403fb55d: mov rsp, r12
    rsp = v9256;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9271;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9284;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9297;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8475;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8913;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8955;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9066;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9124;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9156;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9213;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9419;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9617;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v10099;

    // 0x14001603c: mov rax, rcx
    rax = v10043;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v10043;

    // 0x140016056: imul r10, r9
    r10 = t361;

    // 0x14001605a: mov rbx, r10
    rbx = v10187;

    // 0x14001605d: shr rbx, 0x20
    rbx = t362;

    // 0x140016061: mov rcx, r10
    rcx = v10187;

    // 0x140016064: shr rcx, 0x3c
    rcx = t363;

    // 0x140016068: shr rbx, cl
    rbx = t364;

    // 0x14001606b: xor rbx, r10
    rbx = t365;

    // 0x14001606e: imul rbx, r9
    rbx = t366;

    // 0x140016072: xor rbx, rax
    rbx = t367;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t368;

    // 0x140016099: xor rdi, rax
    rdi = t369;

    // 0x14001609c: xor rdi, rcx
    rdi = t370;

    // 0x14001609f: imul rbx, rdx
    rbx = t371;

    // 0x1400160aa: sub rax, rbx
    rax = t372;

    // 0x1400160ad: mov rcx, rdi
    rcx = v10262;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t373;
    *(uint8_t*)0x7fff001fee4e = t374;
    *(uint8_t*)0x7fff001fee4d = t375;
    *(uint8_t*)0x7fff001fee4c = t376;
    *(uint8_t*)0x7fff001fee4b = t377;
    *(uint8_t*)0x7fff001fee4a = t378;
    *(uint8_t*)0x7fff001fee49 = t379;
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
    *(uint8_t*)0x7fff001fee77 = t380;
    *(uint8_t*)0x7fff001fee76 = t381;
    *(uint8_t*)0x7fff001fee75 = t382;
    *(uint8_t*)0x7fff001fee74 = t383;
    *(uint8_t*)0x7fff001fee73 = t384;
    *(uint8_t*)0x7fff001fee72 = t385;
    *(uint8_t*)0x7fff001fee71 = t386;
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
    *(uint8_t*)0x7fff001fee97 = t387;
    *(uint8_t*)0x7fff001fee96 = t388;
    *(uint8_t*)0x7fff001fee95 = t389;
    *(uint8_t*)0x7fff001fee94 = t390;
    *(uint8_t*)0x7fff001fee93 = t391;
    *(uint8_t*)0x7fff001fee92 = t392;
    *(uint8_t*)0x7fff001fee91 = t393;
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
    *(uint8_t*)0x7fff001feecf = t394;
    *(uint8_t*)0x7fff001feece = t395;
    *(uint8_t*)0x7fff001feecd = t396;
    *(uint8_t*)0x7fff001feecc = t397;
    *(uint8_t*)0x7fff001feecb = t398;
    *(uint8_t*)0x7fff001feeca = t399;
    *(uint8_t*)0x7fff001feec9 = t400;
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
    *(uint8_t*)0x7fff001fee27 = t401;
    *(uint8_t*)0x7fff001fee26 = t402;
    *(uint8_t*)0x7fff001fee25 = t403;
    *(uint8_t*)0x7fff001fee24 = t404;
    *(uint8_t*)0x7fff001fee23 = t405;
    *(uint8_t*)0x7fff001fee22 = t406;
    *(uint8_t*)0x7fff001fee21 = t407;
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
    *(uint8_t*)0x7fff001fef2f = t408;
    *(uint8_t*)0x7fff001fef2e = t409;
    *(uint8_t*)0x7fff001fef2d = t410;
    *(uint8_t*)0x7fff001fef2c = t411;
    *(uint8_t*)0x7fff001fef2b = t412;
    *(uint8_t*)0x7fff001fef2a = t413;
    *(uint8_t*)0x7fff001fef29 = t414;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t415;
    *(uint8_t*)0x7fff001fef3e = t416;
    *(uint8_t*)0x7fff001fef3d = t417;
    *(uint8_t*)0x7fff001fef3c = t418;
    *(uint8_t*)0x7fff001fef3b = t419;
    *(uint8_t*)0x7fff001fef3a = t420;
    *(uint8_t*)0x7fff001fef39 = t421;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t422;
    *(uint8_t*)0x7fff001fef46 = t423;
    *(uint8_t*)0x7fff001fef45 = t424;
    *(uint8_t*)0x7fff001fef44 = t425;
    *(uint8_t*)0x7fff001fef43 = t426;
    *(uint8_t*)0x7fff001fef42 = t427;
    *(uint8_t*)0x7fff001fef41 = t428;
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
    *(uint8_t*)0x7fff001fef67 = t429;
    *(uint8_t*)0x7fff001fef66 = t430;
    *(uint8_t*)0x7fff001fef65 = t431;
    *(uint8_t*)0x7fff001fef64 = t432;
    *(uint8_t*)0x7fff001fef63 = t433;
    *(uint8_t*)0x7fff001fef62 = t434;
    *(uint8_t*)0x7fff001fef61 = t435;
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
    *(uint8_t*)0x7fff001fef97 = t436;
    *(uint8_t*)0x7fff001fef96 = t437;
    *(uint8_t*)0x7fff001fef95 = t438;
    *(uint8_t*)0x7fff001fef94 = t439;
    *(uint8_t*)0x7fff001fef93 = t440;
    *(uint8_t*)0x7fff001fef92 = t441;
    *(uint8_t*)0x7fff001fef91 = t442;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t443;
    *(uint8_t*)0x7fff001fef9e = t444;
    *(uint8_t*)0x7fff001fef9d = t445;
    *(uint8_t*)0x7fff001fef9c = t446;
    *(uint8_t*)0x7fff001fef9b = t447;
    *(uint8_t*)0x7fff001fef9a = t448;
    *(uint8_t*)0x7fff001fef99 = t449;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t450;
    *(uint8_t*)0x7fff001fefb6 = t451;
    *(uint8_t*)0x7fff001fefb5 = t452;
    *(uint8_t*)0x7fff001fefb4 = t453;
    *(uint8_t*)0x7fff001fefb3 = t454;
    *(uint8_t*)0x7fff001fefb2 = t455;
    *(uint8_t*)0x7fff001fefb1 = t456;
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

    // 0x1404194b3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421c848f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421c84a0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140cb4932: push rbp
    *(uint8_t*)0x7fff001fee37 = t429;
    *(uint8_t*)0x7fff001fee36 = t430;
    *(uint8_t*)0x7fff001fee35 = t431;
    *(uint8_t*)0x7fff001fee34 = t432;
    *(uint8_t*)0x7fff001fee33 = t433;
    *(uint8_t*)0x7fff001fee32 = t434;
    *(uint8_t*)0x7fff001fee31 = t435;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140cb4956: mov qword ptr [rbp - 0x198], r15
    *(uint8_t*)0x7fff001fec9f = t457;
    *(uint8_t*)0x7fff001fec9e = t458;
    *(uint8_t*)0x7fff001fec9d = t459;
    *(uint8_t*)0x7fff001fec9c = t460;
    *(uint8_t*)0x7fff001fec9b = t461;
    *(uint8_t*)0x7fff001fec9a = t462;
    *(uint8_t*)0x7fff001fec99 = t463;
    *(uint64_t*)0x7fff001fec98 = v2796;

    // 0x140cb4976: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t464;
    *(uint8_t*)0x7fff001fed56 = t465;
    *(uint8_t*)0x7fff001fed55 = t466;
    *(uint8_t*)0x7fff001fed54 = t467;
    *(uint8_t*)0x7fff001fed53 = t468;
    *(uint8_t*)0x7fff001fed52 = t469;
    *(uint8_t*)0x7fff001fed51 = t470;
    *(uint64_t*)0x7fff001fed50 = v2813;

    // 0x140cb499e: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1cae24366a5c1d7c;

    // 0x140cb49ba: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2870;

    // 0x140cb49d2: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = t471;
    *(uint8_t*)0x7fff001fee2e = t472;
    *(uint8_t*)0x7fff001fee2d = t473;
    *(uint8_t*)0x7fff001fee2c = t474;
    *(uint8_t*)0x7fff001fee2b = t475;
    *(uint8_t*)0x7fff001fee2a = t476;
    *(uint8_t*)0x7fff001fee29 = t477;
    *(uint64_t*)0x7fff001fee28 = v2907;

    // 0x140cb49d9: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2857;

    // 0x140cb49f8: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x6;
    *(uint8_t*)0x7fff001fec8e = 0xb7;
    *(uint8_t*)0x7fff001fec8d = 0x54;
    *(uint8_t*)0x7fff001fec8c = 0x25;
    *(uint8_t*)0x7fff001fec8b = 0x21;
    *(uint8_t*)0x7fff001fec8a = 0xe5;
    *(uint8_t*)0x7fff001fec89 = 0x59;
    *(uint64_t*)0x7fff001fec88 = v2959;

    // 0x140cb4a03: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x6;
    *(uint8_t*)0x7fff001feca6 = 0xb7;
    *(uint8_t*)0x7fff001feca5 = 0xd4;
    *(uint8_t*)0x7fff001feca4 = 0x24;
    *(uint8_t*)0x7fff001feca3 = 0x22;
    *(uint8_t*)0x7fff001feca2 = 0x5;
    *(uint8_t*)0x7fff001feca1 = 0x49;
    *(uint64_t*)0x7fff001feca0 = v2977;

    // 0x140cb4a22: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = t478;
    *(uint8_t*)0x7fff001fecae = t479;
    *(uint8_t*)0x7fff001fecad = t480;
    *(uint8_t*)0x7fff001fecac = t481;
    *(uint8_t*)0x7fff001fecab = t482;
    *(uint8_t*)0x7fff001fecaa = t483;
    *(uint8_t*)0x7fff001feca9 = t484;
    *(uint64_t*)0x7fff001feca8 = v3002;

    // 0x140cb4a31: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = t485;
    *(uint8_t*)0x7fff001fec96 = t486;
    *(uint8_t*)0x7fff001fec95 = t487;
    *(uint8_t*)0x7fff001fec94 = t488;
    *(uint8_t*)0x7fff001fec93 = t489;
    *(uint8_t*)0x7fff001fec92 = t490;
    *(uint8_t*)0x7fff001fec91 = t491;
    *(uint64_t*)0x7fff001fec90 = v3021;

    // 0x140cb4a3c: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x36;
    *(uint8_t*)0x7fff001fed46 = 0xc3;
    *(uint8_t*)0x7fff001fed45 = 0x81;
    *(uint8_t*)0x7fff001fed44 = 0x2e;
    *(uint8_t*)0x7fff001fed43 = 0x51;
    *(uint8_t*)0x7fff001fed42 = 0x7;
    *(uint8_t*)0x7fff001fed41 = 0xba;
    *(uint64_t*)0x7fff001fed40 = v3040;

    // 0x140cb4a48: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t492;
    *(uint8_t*)0x7fff001fedfe = t493;
    *(uint8_t*)0x7fff001fedfd = t494;
    *(uint8_t*)0x7fff001fedfc = t495;
    *(uint8_t*)0x7fff001fedfb = t496;
    *(uint8_t*)0x7fff001fedfa = t497;
    *(uint8_t*)0x7fff001fedf9 = t498;
    *(uint64_t*)0x7fff001fedf8 = v3053;

    // 0x140cb4a51: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t499;
    *(uint8_t*)0x7fff001fedf6 = t500;
    *(uint8_t*)0x7fff001fedf5 = t501;
    *(uint8_t*)0x7fff001fedf4 = t502;
    *(uint8_t*)0x7fff001fedf3 = t503;
    *(uint8_t*)0x7fff001fedf2 = t504;
    *(uint8_t*)0x7fff001fedf1 = t505;
    *(uint64_t*)0x7fff001fedf0 = v3066;

    // 0x140cb4a5a: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x60;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x4;
    *(uint64_t*)0x7fff001fecd0 = v3079;

    // 0x140cb4a66: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t506;
    *(uint8_t*)0x7fff001fed76 = t507;
    *(uint8_t*)0x7fff001fed75 = t508;
    *(uint8_t*)0x7fff001fed74 = t509;
    *(uint8_t*)0x7fff001fed73 = t510;
    *(uint8_t*)0x7fff001fed72 = t511;
    *(uint8_t*)0x7fff001fed71 = t512;
    *(uint64_t*)0x7fff001fed70 = v3092;

    // 0x140cb4a75: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t513;
    *(uint8_t*)0x7fff001fed4e = t514;
    *(uint8_t*)0x7fff001fed4d = t515;
    *(uint8_t*)0x7fff001fed4c = t516;
    *(uint8_t*)0x7fff001fed4b = t517;
    *(uint8_t*)0x7fff001fed4a = t518;
    *(uint8_t*)0x7fff001fed49 = t519;
    *(uint64_t*)0x7fff001fed48 = v3105;

    // 0x140cb4a84: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v3118;

    // 0x140cb4a93: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t520;
    *(uint8_t*)0x7fff001fecc6 = t521;
    *(uint8_t*)0x7fff001fecc5 = t522;
    *(uint8_t*)0x7fff001fecc4 = t523;
    *(uint8_t*)0x7fff001fecc3 = t524;
    *(uint8_t*)0x7fff001fecc2 = t525;
    *(uint8_t*)0x7fff001fecc1 = t526;
    *(uint64_t*)0x7fff001fecc0 = v3131;

    // 0x140cb4aa2: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3144;

    // 0x140cb4ab1: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t527;
    *(uint8_t*)0x7fff001fedd6 = t528;
    *(uint8_t*)0x7fff001fedd5 = t529;
    *(uint8_t*)0x7fff001fedd4 = t530;
    *(uint8_t*)0x7fff001fedd3 = t531;
    *(uint8_t*)0x7fff001fedd2 = t532;
    *(uint8_t*)0x7fff001fedd1 = t533;
    *(uint64_t*)0x7fff001fedd0 = v3157;

    // 0x140cb4abd: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t534;
    *(uint8_t*)0x7fff001fee26 = t535;
    *(uint8_t*)0x7fff001fee25 = t536;
    *(uint8_t*)0x7fff001fee24 = t537;
    *(uint8_t*)0x7fff001fee23 = t538;
    *(uint8_t*)0x7fff001fee22 = t539;
    *(uint8_t*)0x7fff001fee21 = t540;
    *(uint64_t*)0x7fff001fee20 = v3170;

    // 0x140cb4ac9: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t541;
    *(uint8_t*)0x7fff001fed6e = t542;
    *(uint8_t*)0x7fff001fed6d = t543;
    *(uint8_t*)0x7fff001fed6c = t544;
    *(uint8_t*)0x7fff001fed6b = t545;
    *(uint8_t*)0x7fff001fed6a = t546;
    *(uint8_t*)0x7fff001fed69 = t547;
    *(uint64_t*)0x7fff001fed68 = v3183;

    // 0x140cb4b07: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3240;

    // 0x140cb4b80: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3260;

    // 0x140cb4bae: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x140cb4bc4: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3460;

    // 0x140cb4bea: mov qword ptr [rbp - 0x178], r12
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x7f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x1f;
    *(uint8_t*)0x7fff001fecb9 = 0xee;
    *(uint64_t*)0x7fff001fecb8 = v2673;

    // 0x140cb4c12: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3551;

    // 0x140cb4c46: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3624;

    // 0x140cb4c79: mov qword ptr [rcx + rax], rsi
    *(uint64_t*)0x7fff001fec70 = v3691;

    // 0x140cb4cb2: cmp rcx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cb4cc3: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t548;
    *(uint8_t*)0x7fff001fee2e = t549;
    *(uint8_t*)0x7fff001fee2d = t550;
    *(uint8_t*)0x7fff001fee2c = t551;
    *(uint8_t*)0x7fff001fee2b = t552;
    *(uint8_t*)0x7fff001fee2a = t553;
    *(uint8_t*)0x7fff001fee29 = t554;
    *(uint64_t*)0x7fff001fee28 = v3740;

    // 0x140cb4cc7: mov qword ptr [rsi + r15], rax
    *(uint64_t*)0x7fff001fec70 = v3783;

    // 0x140cb4ccb: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t555;
    *(uint8_t*)0x7fff001fedee = t556;
    *(uint8_t*)0x7fff001feded = t557;
    *(uint8_t*)0x7fff001fedec = t558;
    *(uint8_t*)0x7fff001fedeb = t559;
    *(uint8_t*)0x7fff001fedea = t560;
    *(uint8_t*)0x7fff001fede9 = t561;
    *(uint64_t*)0x7fff001fede8 = v3726;

    // 0x140cb4cf7: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = v3804;
    *(uint8_t*)0x7fff001fed8e = v3805;
    *(uint8_t*)0x7fff001fed8d = v3806;
    *(uint8_t*)0x7fff001fed8c = v3807;
    *(uint8_t*)0x7fff001fed8b = v3808;
    *(uint8_t*)0x7fff001fed8a = v3809;
    *(uint8_t*)0x7fff001fed89 = v3810;
    *(uint64_t*)0x7fff001fed88 = v3877;

    // 0x140cb4d08: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t562;
    *(uint8_t*)0x7fff001fece6 = t563;
    *(uint8_t*)0x7fff001fece5 = t564;
    *(uint8_t*)0x7fff001fece4 = t565;
    *(uint8_t*)0x7fff001fece3 = t566;
    *(uint8_t*)0x7fff001fece2 = t567;
    *(uint8_t*)0x7fff001fece1 = t568;
    *(uint64_t*)0x7fff001fece0 = v3899;

    // 0x140cb4d12: cmp rax, 1
    *(bytes<0>*)<sym> = t569;

    // 0x140cb4d16: adc ecx, 0
    *(bytes<0>*)<sym> = t570;

    // 0x140cb4d20: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t571;
    *(uint8_t*)0x7fff001fed5e = t572;
    *(uint8_t*)0x7fff001fed5d = t573;
    *(uint8_t*)0x7fff001fed5c = t574;
    *(uint8_t*)0x7fff001fed5b = t575;
    *(uint8_t*)0x7fff001fed5a = t576;
    *(uint8_t*)0x7fff001fed59 = t577;
    *(uint64_t*)0x7fff001fed58 = v3948;

    // 0x140cb4d27: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v3196;

    // 0x140cb4d3b: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x10;
    *(uint64_t*)0x7fff001fece8 = v3986;

    // 0x140cb4d4c: cmp rcx, rax
    *(bytes<0>*)<sym> = v3999;

    // 0x140cb4d59: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v4038;

    // 0x140cb4d80: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t578;
    *(uint8_t*)0x7fff001fee0e = t579;
    *(uint8_t*)0x7fff001fee0d = t580;
    *(uint8_t*)0x7fff001fee0c = t581;
    *(uint8_t*)0x7fff001fee0b = t582;
    *(uint8_t*)0x7fff001fee0a = t583;
    *(uint8_t*)0x7fff001fee09 = t584;
    *(uint64_t*)0x7fff001fee08 = v4094;

    // 0x140cb4dc4: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t585;
    *(uint8_t*)0x7fff001fee26 = t586;
    *(uint8_t*)0x7fff001fee25 = t587;
    *(uint8_t*)0x7fff001fee24 = t588;
    *(uint8_t*)0x7fff001fee23 = t589;
    *(uint8_t*)0x7fff001fee22 = t590;
    *(uint8_t*)0x7fff001fee21 = t591;
    *(uint64_t*)0x7fff001fee20 = v4182;

    // 0x140cb4de6: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3573;

    // 0x140cb4e10: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v4279;

    // 0x140cb4e42: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t592;
    *(uint8_t*)0x7fff001fedce = t593;
    *(uint8_t*)0x7fff001fedcd = t594;
    *(uint8_t*)0x7fff001fedcc = t595;
    *(uint8_t*)0x7fff001fedcb = t596;
    *(uint8_t*)0x7fff001fedca = t597;
    *(uint8_t*)0x7fff001fedc9 = t598;
    *(uint64_t*)0x7fff001fedc8 = v4345;

    // 0x140cb4e4a: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t599;
    *(uint8_t*)0x7fff001fedae = t600;
    *(uint8_t*)0x7fff001fedad = t601;
    *(uint8_t*)0x7fff001fedac = t602;
    *(uint8_t*)0x7fff001fedab = t603;
    *(uint8_t*)0x7fff001fedaa = t604;
    *(uint8_t*)0x7fff001feda9 = t605;
    *(uint64_t*)0x7fff001feda8 = v4360;

    // 0x140cb4e62: cmp r9, rbx
    *(bytes<0>*)<sym> = 0xeffbaae35e8bfbe3;

    // 0x140cb4e74: cmp r9, r8
    *(bytes<0>*)<sym> = 0xeffbaae35e8bfbe4;

    // 0x140cb4e7b: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v4410;

    // 0x140cb4e98: cmp r9, r8
    *(bytes<0>*)<sym> = 0xcebbcb41fc1fcb1c;

    // 0x140cb4ec2: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4505;

    // 0x140cb4ed2: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v4548;

    // 0x140cb4f45: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x1;
    *(uint8_t*)0x7fff001fed21 = 0x60;
    *(uint64_t*)0x7fff001fed20 = v4672;

    // 0x140cb4f72: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v4468;

    // 0x140cb4f86: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0xf3;
    *(uint8_t*)0x7fff001fed0e = 0xf8;
    *(uint8_t*)0x7fff001fed0d = 0x59;
    *(uint8_t*)0x7fff001fed0c = 0x1d;
    *(uint8_t*)0x7fff001fed0b = 0xe9;
    *(uint8_t*)0x7fff001fed0a = 0x4b;
    *(uint8_t*)0x7fff001fed09 = 0xc8;
    *(uint64_t*)0x7fff001fed08 = v4754;

    // 0x140cb4ff3: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x40;
    *(uint8_t*)0x7fff001fed86 = 0x7d;
    *(uint8_t*)0x7fff001fed85 = 0xdb;
    *(uint8_t*)0x7fff001fed84 = 0x7d;
    *(uint8_t*)0x7fff001fed83 = 0x66;
    *(uint8_t*)0x7fff001fed82 = 0xa0;
    *(uint8_t*)0x7fff001fed81 = 0x4a;
    *(uint64_t*)0x7fff001fed80 = v4868;

    // 0x140cb5065: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t606;
    *(uint8_t*)0x7fff001fecfe = t607;
    *(uint8_t*)0x7fff001fecfd = t608;
    *(uint8_t*)0x7fff001fecfc = t609;
    *(uint8_t*)0x7fff001fecfb = t610;
    *(uint8_t*)0x7fff001fecfa = t611;
    *(uint8_t*)0x7fff001fecf9 = t612;
    *(uint64_t*)0x7fff001fecf8 = v4999;

    // 0x140cb5083: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t613;
    *(uint8_t*)0x7fff001fecf6 = t614;
    *(uint8_t*)0x7fff001fecf5 = t615;
    *(uint8_t*)0x7fff001fecf4 = t616;
    *(uint8_t*)0x7fff001fecf3 = t617;
    *(uint8_t*)0x7fff001fecf2 = t618;
    *(uint8_t*)0x7fff001fecf1 = t619;
    *(uint64_t*)0x7fff001fecf0 = v5039;

    // 0x140cb5092: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5059;

    // 0x140cb50e7: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t620;
    *(uint8_t*)0x7fff001fed06 = t621;
    *(uint8_t*)0x7fff001fed05 = t622;
    *(uint8_t*)0x7fff001fed04 = t623;
    *(uint8_t*)0x7fff001fed03 = t624;
    *(uint8_t*)0x7fff001fed02 = t625;
    *(uint8_t*)0x7fff001fed01 = t626;
    *(uint64_t*)0x7fff001fed00 = v5165;

    // 0x140cb5120: and r10d, edi
    *(bytes<0>*)<sym> = t627;

    // 0x140cb5123: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t628;
    *(uint8_t*)0x7fff001fed1e = t629;
    *(uint8_t*)0x7fff001fed1d = t630;
    *(uint8_t*)0x7fff001fed1c = t631;
    *(uint8_t*)0x7fff001fed1b = t632;
    *(uint8_t*)0x7fff001fed1a = t633;
    *(uint8_t*)0x7fff001fed19 = t634;
    *(uint64_t*)0x7fff001fed18 = v5230;

    // 0x140cb51f5: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t635;
    *(uint8_t*)0x7fff001fee16 = t636;
    *(uint8_t*)0x7fff001fee15 = t637;
    *(uint8_t*)0x7fff001fee14 = t638;
    *(uint8_t*)0x7fff001fee13 = t639;
    *(uint8_t*)0x7fff001fee12 = t640;
    *(uint8_t*)0x7fff001fee11 = t641;
    *(uint64_t*)0x7fff001fee10 = v5471;

    // 0x140cb5214: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5512;

    // 0x140cb525d: mov qword ptr [rbx + r11], rcx
    *(uint8_t*)0x7fff001fec77 = t642;
    *(uint8_t*)0x7fff001fec76 = t643;
    *(uint8_t*)0x7fff001fec75 = t644;
    *(uint8_t*)0x7fff001fec74 = t645;
    *(uint8_t*)0x7fff001fec73 = t646;
    *(uint8_t*)0x7fff001fec72 = t647;
    *(uint8_t*)0x7fff001fec71 = t648;
    *(uint64_t*)0x7fff001fec70 = v5587;

    // 0x140cb5261: and r9d, r15d
    *(bytes<0>*)<sym> = t649;

    // 0x140cb5264: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t650;
    *(uint8_t*)0x7fff001fedee = t651;
    *(uint8_t*)0x7fff001feded = t652;
    *(uint8_t*)0x7fff001fedec = t653;
    *(uint8_t*)0x7fff001fedeb = t654;
    *(uint8_t*)0x7fff001fedea = t655;
    *(uint8_t*)0x7fff001fede9 = t656;
    *(uint64_t*)0x7fff001fede8 = v5605;

    // 0x140cb5272: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t657;
    *(uint8_t*)0x7fff001fed8e = t658;
    *(uint8_t*)0x7fff001fed8d = t659;
    *(uint8_t*)0x7fff001fed8c = t660;
    *(uint8_t*)0x7fff001fed8b = t661;
    *(uint8_t*)0x7fff001fed8a = t662;
    *(uint8_t*)0x7fff001fed89 = t663;
    *(uint64_t*)0x7fff001fed88 = v5634;

    // 0x140cb5344: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0xb3;
    *(uint8_t*)0x7fff001fedbe = 0xc8;
    *(uint8_t*)0x7fff001fedbd = 0xe6;
    *(uint8_t*)0x7fff001fedbc = 0x3c;
    *(uint8_t*)0x7fff001fedbb = 0xc7;
    *(uint8_t*)0x7fff001fedba = 0x9a;
    *(uint8_t*)0x7fff001fedb9 = 0x68;
    *(uint64_t*)0x7fff001fedb8 = v4700;

    // 0x140cb5360: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5911;

    // 0x140cb53a8: mov qword ptr [rcx + r10], r11
    *(uint64_t*)0x7fff001fec70 = v5981;

    // 0x140cb53c3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xea422a56226f9de8;

    // 0x140cb53d7: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6035;

    // 0x140cb540a: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0xe7;
    *(uint8_t*)0x7fff001fed96 = 0xc9;
    *(uint8_t*)0x7fff001fed95 = 0xc7;
    *(uint8_t*)0x7fff001fed94 = 0x5e;
    *(uint8_t*)0x7fff001fed93 = 0x44;
    *(uint8_t*)0x7fff001fed92 = 0xa4;
    *(uint8_t*)0x7fff001fed91 = 0xbc;
    *(uint64_t*)0x7fff001fed90 = v6106;

    // 0x140cb54e3: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t664;
    *(uint8_t*)0x7fff001fedb6 = t665;
    *(uint8_t*)0x7fff001fedb5 = t666;
    *(uint8_t*)0x7fff001fedb4 = t667;
    *(uint8_t*)0x7fff001fedb3 = t668;
    *(uint8_t*)0x7fff001fedb2 = t669;
    *(uint8_t*)0x7fff001fedb1 = t670;
    *(uint64_t*)0x7fff001fedb0 = v6215;

    // 0x140cb554f: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6467;

    // 0x140cb5599: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6548;

    // 0x140cb55a7: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t671;
    *(uint8_t*)0x7fff001feda6 = t672;
    *(uint8_t*)0x7fff001feda5 = t673;
    *(uint8_t*)0x7fff001feda4 = t674;
    *(uint8_t*)0x7fff001feda3 = t675;
    *(uint8_t*)0x7fff001feda2 = t676;
    *(uint8_t*)0x7fff001feda1 = t677;
    *(uint64_t*)0x7fff001feda0 = v6577;

    // 0x140cb55e8: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t678;
    *(uint8_t*)0x7fff001fedce = t679;
    *(uint8_t*)0x7fff001fedcd = t680;
    *(uint8_t*)0x7fff001fedcc = t681;
    *(uint8_t*)0x7fff001fedcb = t682;
    *(uint8_t*)0x7fff001fedca = t683;
    *(uint8_t*)0x7fff001fedc9 = t684;
    *(uint64_t*)0x7fff001fedc8 = v6669;

    // 0x140cb560d: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = t685;
    *(uint8_t*)0x7fff001fedfe = t686;
    *(uint8_t*)0x7fff001fedfd = t687;
    *(uint8_t*)0x7fff001fedfc = t688;
    *(uint8_t*)0x7fff001fedfb = t689;
    *(uint8_t*)0x7fff001fedfa = t690;
    *(uint8_t*)0x7fff001fedf9 = t691;
    *(uint64_t*)0x7fff001fedf8 = v6730;

    // 0x140cb561d: mov eax, edi
    *(bytes<0>*)<sym> = t692;

    // 0x140cb561f: and eax, ecx
    *(bytes<0>*)<sym> = t693;

    // 0x140cb5621: add eax, eax
    *(bytes<0>*)<sym> = t694;

    // 0x140cb5623: lea ebx, [rdi + rcx]
    *(bytes<0>*)<sym> = t695;

    // 0x140cb562c: and ebx, r14d
    *(bytes<0>*)<sym> = t696;

    // 0x140cb562f: neg eax
    *(bytes<0>*)<sym> = t697;

    // 0x140cb5631: lea edx, [rdi + rax]
    *(bytes<0>*)<sym> = t698;

    // 0x140cb5634: add edx, 0x19f035
    *(bytes<0>*)<sym> = t699;

    // 0x140cb563a: and edx, r14d
    *(bytes<0>*)<sym> = t700;

    // 0x140cb564e: and eax, 0xb9469c
    *(bytes<0>*)<sym> = t701;

    // 0x140cb5655: cmp ebx, ecx
    *(bytes<0>*)<sym> = t702;

    // 0x140cb565d: cmp edx, ebx
    *(bytes<0>*)<sym> = t703;

    // 0x140cb5662: add esi, edi
    *(bytes<0>*)<sym> = t704;

    // 0x140cb566a: lea r9d, [rsi + r15]
    *(bytes<0>*)<sym> = t705;

    // 0x140cb5671: sub r9d, eax
    *(bytes<0>*)<sym> = t706;

    // 0x140cb5674: sub r9d, ecx
    *(bytes<0>*)<sym> = t707;

    // 0x140cb5681: and ebx, r14d
    *(bytes<0>*)<sym> = t708;

    // 0x140cb5684: and r12d, r14d
    *(bytes<0>*)<sym> = t709;

    // 0x140cb5692: and r11d, 0x3903
    *(bytes<0>*)<sym> = t710;

    // 0x140cb569c: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t711;

    // 0x140cb56a6: and r13d, edi
    *(bytes<0>*)<sym> = t712;

    // 0x140cb56ab: cmp ebx, r15d
    *(bytes<0>*)<sym> = t713;

    // 0x140cb56b2: or esi, r13d
    *(bytes<0>*)<sym> = t714;

    // 0x140cb56b7: cmp r12d, ebx
    *(bytes<0>*)<sym> = t715;

    // 0x140cb56cd: or eax, ecx
    *(bytes<0>*)<sym> = t716;

    // 0x140cb56cf: neg eax
    *(bytes<0>*)<sym> = t717;

    // 0x140cb56d3: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = t718;

    // 0x140cb56db: and ebx, ecx
    *(bytes<0>*)<sym> = t719;

    // 0x140cb56dd: or ebx, edi
    *(bytes<0>*)<sym> = t720;

    // 0x140cb56df: add ebx, r11d
    *(bytes<0>*)<sym> = t721;

    // 0x140cb56e2: add esi, r9d
    *(bytes<0>*)<sym> = t722;

    // 0x140cb56e5: sub esi, ebx
    *(bytes<0>*)<sym> = t723;

    // 0x140cb56e7: add esi, 0x1c81
    *(bytes<0>*)<sym> = t724;

    // 0x140cb5720: shr eax, cl
    *(bytes<0>*)<sym> = t725;

    // 0x140cb5722: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t726;
    *(uint8_t*)0x7fff001fedae = t727;
    *(uint8_t*)0x7fff001fedad = t728;
    *(uint8_t*)0x7fff001fedac = t729;
    *(uint8_t*)0x7fff001fedab = t730;
    *(uint8_t*)0x7fff001fedaa = t731;
    *(uint8_t*)0x7fff001feda9 = t732;
    *(uint64_t*)0x7fff001feda8 = v7186;

    // 0x140cb5740: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t733;
    *(uint8_t*)0x7fff001fed2e = t734;
    *(uint8_t*)0x7fff001fed2d = t735;
    *(uint8_t*)0x7fff001fed2c = t736;
    *(uint8_t*)0x7fff001fed2b = t654;
    *(uint8_t*)0x7fff001fed2a = t655;
    *(uint8_t*)0x7fff001fed29 = t656;
    *(uint64_t*)0x7fff001fed28 = v7246;

    // 0x140cb574b: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t737;
    *(uint8_t*)0x7fff001fee26 = t738;
    *(uint8_t*)0x7fff001fee25 = t739;
    *(uint8_t*)0x7fff001fee24 = t740;
    *(uint8_t*)0x7fff001fee23 = t654;
    *(uint8_t*)0x7fff001fee22 = t655;
    *(uint8_t*)0x7fff001fee21 = t656;
    *(uint64_t*)0x7fff001fee20 = v7264;

    // 0x140cb5772: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t741;
    *(uint8_t*)0x7fff001fedfe = t742;
    *(uint8_t*)0x7fff001fedfd = t743;
    *(uint8_t*)0x7fff001fedfc = t744;
    *(uint8_t*)0x7fff001fedfb = t745;
    *(uint8_t*)0x7fff001fedfa = t746;
    *(uint8_t*)0x7fff001fedf9 = t747;
    *(uint64_t*)0x7fff001fedf8 = v7336;

    // 0x140cb57d0: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t748;
    *(uint8_t*)0x7fff001fedf6 = t749;
    *(uint8_t*)0x7fff001fedf5 = t750;
    *(uint8_t*)0x7fff001fedf4 = t751;
    *(uint8_t*)0x7fff001fedf3 = t752;
    *(uint8_t*)0x7fff001fedf2 = t753;
    *(uint8_t*)0x7fff001fedf1 = t754;
    *(uint64_t*)0x7fff001fedf0 = v7446;

    // 0x140cb57d7: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = t755;
    *(uint8_t*)0x7fff001fed36 = t756;
    *(uint8_t*)0x7fff001fed35 = t757;
    *(uint8_t*)0x7fff001fed34 = t758;
    *(uint8_t*)0x7fff001fed33 = t759;
    *(uint8_t*)0x7fff001fed32 = t760;
    *(uint8_t*)0x7fff001fed31 = t761;
    *(uint64_t*)0x7fff001fed30 = v7461;

    // 0x140cb5817: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cb5851: cmp r12, r9
    *(bytes<0>*)<sym> = v7412;

    // 0x140cb5857: cmp rsi, r9
    *(bytes<0>*)<sym> = v7489;

    // 0x140cb587b: cmp edi, ebx
    *(bytes<0>*)<sym> = 0xefe44c;

    // 0x140cb58be: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cb58d7: mov qword ptr [r12 + r8], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v7859;

    // 0x140cb58e3: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cb58f6: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xa25af9;

    // 0x140cb596b: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8072;

    // 0x140cb5975: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t762;
    *(uint8_t*)0x7fff001fedf6 = t763;
    *(uint8_t*)0x7fff001fedf5 = t764;
    *(uint8_t*)0x7fff001fedf4 = t765;
    *(uint8_t*)0x7fff001fedf3 = t766;
    *(uint8_t*)0x7fff001fedf2 = t767;
    *(uint8_t*)0x7fff001fedf1 = t768;
    *(uint64_t*)0x7fff001fedf0 = v8096;

    // 0x140cb5987: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0xea;
    *(uint8_t*)0x7fff001fede6 = 0x9;
    *(uint8_t*)0x7fff001fede5 = 0x65;
    *(uint8_t*)0x7fff001fede4 = 0x90;
    *(uint8_t*)0x7fff001fede3 = 0xa9;
    *(uint8_t*)0x7fff001fede2 = 0x73;
    *(uint8_t*)0x7fff001fede1 = 0x48;
    *(uint64_t*)0x7fff001fede0 = v8117;

    // 0x140cb59c6: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t769;
    *(uint8_t*)0x7fff001fedc6 = t770;
    *(uint8_t*)0x7fff001fedc5 = t771;
    *(uint8_t*)0x7fff001fedc4 = t772;
    *(uint8_t*)0x7fff001fedc3 = t773;
    *(uint8_t*)0x7fff001fedc2 = t774;
    *(uint8_t*)0x7fff001fedc1 = t775;
    *(uint64_t*)0x7fff001fedc0 = v8213;

    // 0x140cb5a09: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cb5a12: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x1000;

    // 0x140cb5a7d: mov eax, r15d
    *(bytes<0>*)<sym> = t776;

    // 0x140cb5a80: neg eax
    *(bytes<0>*)<sym> = t777;

    // 0x140cb5a88: and eax, r14d
    *(bytes<0>*)<sym> = t778;

    // 0x140cb5a95: sub edx, r15d
    *(bytes<0>*)<sym> = t779;

    // 0x140cb5a98: and edx, r14d
    *(bytes<0>*)<sym> = t780;

    // 0x140cb5aa2: mov r10d, r15d
    *(bytes<0>*)<sym> = t776;

    // 0x140cb5aa5: shr r10d, 0xd
    *(bytes<0>*)<sym> = t781;

    // 0x140cb5aab: cmp ax, dx
    *(bytes<0>*)<sym> = t782;

    // 0x140cb5ac2: movups xmmword ptr [r9 + rsi], xmm0
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint128_t*)0x7fff001fec70 = 0x0;

    // 0x140cb5aca: test eax, eax
    *(bytes<0>*)<sym> = v8499;

    // 0x140cb5ad0: add r12d, ecx
    *(bytes<0>*)<sym> = t783;

    // 0x140cb5ad6: sub eax, r10d
    *(bytes<0>*)<sym> = t784;

    // 0x140cb5ad9: sub eax, r9d
    *(bytes<0>*)<sym> = t785;

    // 0x140cb5ade: shl eax, 0xd
    *(bytes<0>*)<sym> = t786;

    // 0x140cb5ae1: or eax, edx
    *(bytes<0>*)<sym> = t787;

    // 0x140cb5ae3: and esi, r14d
    *(bytes<0>*)<sym> = t788;

    // 0x140cb5ae6: add r10d, r9d
    *(bytes<0>*)<sym> = t789;

    // 0x140cb5ae9: neg r10d
    *(bytes<0>*)<sym> = t790;

    // 0x140cb5aec: and r10d, r14d
    *(bytes<0>*)<sym> = t791;

    // 0x140cb5af3: shr r15d, 0x1a
    *(bytes<0>*)<sym> = t792;

    // 0x140cb5af7: cmp r10w, si
    *(bytes<0>*)<sym> = t793;

    // 0x140cb5afe: test r12d, 0x1fff
    *(bytes<0>*)<sym> = t794;

    // 0x140cb5b0e: test r10d, r10d
    *(bytes<0>*)<sym> = v8677;

    // 0x140cb5b27: movzx ecx, cl
    *(bytes<0>*)<sym> = t795;
    *(bytes<0>*)<sym> = t796;

    // 0x140cb5b2a: shl ecx, 0x1a
    *(bytes<0>*)<sym> = t797;

    // 0x140cb5b2d: and eax, 0x3ffffff
    *(bytes<0>*)<sym> = t798;

    // 0x140cb5b32: or eax, ecx
    *(bytes<0>*)<sym> = t799;

    // 0x140cb5c8c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x3f;
    *(uint8_t*)0x7fff001fedd6 = 0x3b;
    *(uint8_t*)0x7fff001fedd5 = 0xaf;
    *(uint8_t*)0x7fff001fedd4 = 0x2f;
    *(uint8_t*)0x7fff001fedd3 = 0x9d;
    *(uint8_t*)0x7fff001fedd2 = 0x3c;
    *(uint8_t*)0x7fff001fedd1 = 0x53;
    *(uint64_t*)0x7fff001fedd0 = v9186;

    // 0x140cb5ccc: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t800;
    *(uint8_t*)0x7fff001fee46 = t801;
    *(uint8_t*)0x7fff001fee45 = t802;
    *(uint8_t*)0x7fff001fee44 = t803;
    *(uint8_t*)0x7fff001fee43 = t804;
    *(uint8_t*)0x7fff001fee42 = t805;
    *(uint8_t*)0x7fff001fee41 = t806;
    *(uint64_t*)0x7fff001fee40 = v9258;

    // 0x140cb5cd4: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t807;
    *(uint8_t*)0x7fff001fee4e = t808;
    *(uint8_t*)0x7fff001fee4d = t809;
    *(uint8_t*)0x7fff001fee4c = t810;
    *(uint8_t*)0x7fff001fee4b = t811;
    *(uint8_t*)0x7fff001fee4a = t812;
    *(uint8_t*)0x7fff001fee49 = t813;
    *(uint64_t*)0x7fff001fee48 = v9271;

    // 0x140cb5cdd: mov qword ptr [r12 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t814;
    *(uint8_t*)0x7fff001fee76 = t815;
    *(uint8_t*)0x7fff001fee75 = t816;
    *(uint8_t*)0x7fff001fee74 = t817;
    *(uint8_t*)0x7fff001fee73 = t818;
    *(uint8_t*)0x7fff001fee72 = t819;
    *(uint8_t*)0x7fff001fee71 = t820;
    *(uint64_t*)0x7fff001fee70 = v9284;

    // 0x140cb5ce6: mov qword ptr [r12 + 0x48], r15
    *(uint8_t*)0x7fff001fee8f = t821;
    *(uint8_t*)0x7fff001fee8e = t822;
    *(uint8_t*)0x7fff001fee8d = t823;
    *(uint8_t*)0x7fff001fee8c = t824;
    *(uint8_t*)0x7fff001fee8b = t825;
    *(uint8_t*)0x7fff001fee8a = t826;
    *(uint8_t*)0x7fff001fee89 = t827;
    *(uint64_t*)0x7fff001fee88 = v9297;

    // 0x140cb5ceb: mov qword ptr [r12 + 0x50], r13
    *(uint8_t*)0x7fff001fee97 = t828;
    *(uint8_t*)0x7fff001fee96 = t829;
    *(uint8_t*)0x7fff001fee95 = t830;
    *(uint8_t*)0x7fff001fee94 = t831;
    *(uint8_t*)0x7fff001fee93 = t832;
    *(uint8_t*)0x7fff001fee92 = t833;
    *(uint8_t*)0x7fff001fee91 = t834;
    *(uint64_t*)0x7fff001fee90 = v8475;

    // 0x140cb5cf0: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t835;
    *(uint8_t*)0x7fff001feece = t836;
    *(uint8_t*)0x7fff001feecd = t837;
    *(uint8_t*)0x7fff001feecc = t838;
    *(uint8_t*)0x7fff001feecb = t839;
    *(uint8_t*)0x7fff001feeca = t840;
    *(uint8_t*)0x7fff001feec9 = t841;
    *(uint64_t*)0x7fff001feec8 = v8913;

    // 0x140cb5cf8: mov qword ptr [r12 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t842;
    *(uint8_t*)0x7fff001fef2e = t843;
    *(uint8_t*)0x7fff001fef2d = t844;
    *(uint8_t*)0x7fff001fef2c = t845;
    *(uint8_t*)0x7fff001fef2b = t846;
    *(uint8_t*)0x7fff001fef2a = t847;
    *(uint8_t*)0x7fff001fef29 = t848;
    *(uint64_t*)0x7fff001fef28 = v8955;

    // 0x140cb5d00: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t849;
    *(uint8_t*)0x7fff001fef36 = t850;
    *(uint8_t*)0x7fff001fef35 = t851;
    *(uint8_t*)0x7fff001fef34 = t852;
    *(uint8_t*)0x7fff001fef33 = t853;
    *(uint8_t*)0x7fff001fef32 = t854;
    *(uint8_t*)0x7fff001fef31 = t855;
    *(uint64_t*)0x7fff001fef30 = v9066;

    // 0x140cb5d08: mov qword ptr [r12 + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = t856;
    *(uint8_t*)0x7fff001fef3e = t857;
    *(uint8_t*)0x7fff001fef3d = t858;
    *(uint8_t*)0x7fff001fef3c = t859;
    *(uint8_t*)0x7fff001fef3b = t860;
    *(uint8_t*)0x7fff001fef3a = t861;
    *(uint8_t*)0x7fff001fef39 = t862;
    *(uint64_t*)0x7fff001fef38 = v9124;

    // 0x140cb5d10: mov qword ptr [r12 + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t863;
    *(uint8_t*)0x7fff001fef66 = t864;
    *(uint8_t*)0x7fff001fef65 = t865;
    *(uint8_t*)0x7fff001fef64 = t866;
    *(uint8_t*)0x7fff001fef63 = t867;
    *(uint8_t*)0x7fff001fef62 = t868;
    *(uint8_t*)0x7fff001fef61 = t869;
    *(uint64_t*)0x7fff001fef60 = v9156;

    // 0x140cb5d18: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t870;
    *(uint8_t*)0x7fff001fef96 = t871;
    *(uint8_t*)0x7fff001fef95 = t872;
    *(uint8_t*)0x7fff001fef94 = t873;
    *(uint8_t*)0x7fff001fef93 = t874;
    *(uint8_t*)0x7fff001fef92 = t875;
    *(uint8_t*)0x7fff001fef91 = t876;
    *(uint64_t*)0x7fff001fef90 = v9213;

    // 0x140cb5d4c: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t877;
    *(uint8_t*)0x7fff001fef9e = t878;
    *(uint8_t*)0x7fff001fef9d = t879;
    *(uint8_t*)0x7fff001fef9c = t880;
    *(uint8_t*)0x7fff001fef9b = t881;
    *(uint8_t*)0x7fff001fef9a = t882;
    *(uint8_t*)0x7fff001fef99 = t883;
    *(uint64_t*)0x7fff001fef98 = v9419;

    // 0x140cb5dff: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t884;
    *(uint8_t*)0x7fff001fefb6 = t885;
    *(uint8_t*)0x7fff001fefb5 = t886;
    *(uint8_t*)0x7fff001fefb4 = t887;
    *(uint8_t*)0x7fff001fefb3 = t888;
    *(uint8_t*)0x7fff001fefb2 = t889;
    *(uint8_t*)0x7fff001fefb1 = t890;
    *(uint64_t*)0x7fff001fefb0 = v9617;

    // 0x140cb5eab: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t891;
    *(uint8_t*)0x7fff001fefde = t892;
    *(uint8_t*)0x7fff001fefdd = t893;
    *(uint8_t*)0x7fff001fefdc = t894;
    *(uint8_t*)0x7fff001fefdb = t895;
    *(uint8_t*)0x7fff001fefda = t896;
    *(uint8_t*)0x7fff001fefd9 = t897;
    *(uint64_t*)0x7fff001fefd8 = v9800;

    // 0x1403fb560: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xb5;
    *(uint64_t*)0x7fff001fee38 = 0x1403fb565;

    // 0x1403fb56d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xb5;
    *(uint64_t*)0x7fff001feff8 = 0x1403fb571;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t898;
    *(uint8_t*)0x7fff001feff6 = t899;
    *(uint8_t*)0x7fff001feff5 = t900;
    *(uint8_t*)0x7fff001feff4 = t901;
    *(uint8_t*)0x7fff001feff3 = t902;
    *(uint8_t*)0x7fff001feff2 = t903;
    *(uint8_t*)0x7fff001feff1 = t904;
    *(uint64_t*)0x7fff001feff0 = v10055;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t905;
    *(uint8_t*)0x7fff001fefee = t906;
    *(uint8_t*)0x7fff001fefed = t907;
    *(uint8_t*)0x7fff001fefec = t908;
    *(uint8_t*)0x7fff001fefeb = t909;
    *(uint8_t*)0x7fff001fefea = t910;
    *(uint8_t*)0x7fff001fefe9 = t911;
    *(uint64_t*)0x7fff001fefe8 = v10063;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t912;
    *(uint8_t*)0x7fff001fefe6 = t913;
    *(uint8_t*)0x7fff001fefe5 = t914;
    *(uint8_t*)0x7fff001fefe4 = t915;
    *(uint8_t*)0x7fff001fefe3 = t916;
    *(uint8_t*)0x7fff001fefe2 = t917;
    *(uint8_t*)0x7fff001fefe1 = t918;
    *(uint64_t*)0x7fff001fefe0 = v10095;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t919;
    *(uint8_t*)0x7fff001fefde = t920;
    *(uint8_t*)0x7fff001fefdd = t921;
    *(uint8_t*)0x7fff001fefdc = t922;
    *(uint8_t*)0x7fff001fefdb = t923;
    *(uint8_t*)0x7fff001fefda = t924;
    *(uint8_t*)0x7fff001fefd9 = t925;
    *(uint64_t*)0x7fff001fefd8 = v10093;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff07f = t926;
    *(uint8_t*)0x7fff001ff07e = t927;
    *(uint8_t*)0x7fff001ff07d = t928;
    *(uint8_t*)0x7fff001ff07c = t929;
    *(uint8_t*)0x7fff001ff07b = t930;
    *(uint8_t*)0x7fff001ff07a = t931;
    *(uint8_t*)0x7fff001ff079 = t932;
    *(uint64_t*)0x7fff001ff078 = v10049;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0x47dbee64c3508639: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t933;
    *(uint8_t*)0x47dbee64c3508639 = t933;

    // 0x47dbee64c350863b: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t934;
    *(uint8_t*)0x47dbee64c3508639 = t934;

    // 0x47dbee64c350863d: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t935;
    *(uint8_t*)0x47dbee64c3508639 = t935;

    // 0x47dbee64c350863f: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t936;
    *(uint8_t*)0x47dbee64c3508639 = t936;

    // 0x47dbee64c3508641: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t937;
    *(uint8_t*)0x47dbee64c3508639 = t937;

    // 0x47dbee64c3508643: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t938;
    *(uint8_t*)0x47dbee64c3508639 = t938;

    // 0x47dbee64c3508645: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t939;
    *(uint8_t*)0x47dbee64c3508639 = t939;

    // 0x47dbee64c3508647: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t940;
    *(uint8_t*)0x47dbee64c3508639 = t940;

    // 0x47dbee64c3508649: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t941;
    *(uint8_t*)0x47dbee64c3508639 = t941;

    // 0x47dbee64c350864b: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t942;
    *(uint8_t*)0x47dbee64c3508639 = t942;

    // 0x47dbee64c350864d: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t943;
    *(uint8_t*)0x47dbee64c3508639 = t943;

    // 0x47dbee64c350864f: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t944;
    *(uint8_t*)0x47dbee64c3508639 = t944;

    // 0x47dbee64c3508651: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t945;
    *(uint8_t*)0x47dbee64c3508639 = t945;

    // 0x47dbee64c3508653: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t946;
    *(uint8_t*)0x47dbee64c3508639 = t946;

    // 0x47dbee64c3508655: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t947;
    *(uint8_t*)0x47dbee64c3508639 = t947;

    // 0x47dbee64c3508657: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t948;
    *(uint8_t*)0x47dbee64c3508639 = t948;

    // 0x47dbee64c3508659: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t949;
    *(uint8_t*)0x47dbee64c3508639 = t949;

    // 0x47dbee64c350865b: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t950;
    *(uint8_t*)0x47dbee64c3508639 = t950;

    // 0x47dbee64c350865d: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t951;
    *(uint8_t*)0x47dbee64c3508639 = t951;

    // 0x47dbee64c350865f: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t952;
    *(uint8_t*)0x47dbee64c3508639 = t952;

    // 0x47dbee64c3508661: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t953;
    *(uint8_t*)0x47dbee64c3508639 = t953;

    // 0x47dbee64c3508663: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t954;
    *(uint8_t*)0x47dbee64c3508639 = t954;

    // 0x47dbee64c3508665: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t955;
    *(uint8_t*)0x47dbee64c3508639 = t955;

    // 0x47dbee64c3508667: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t956;
    *(uint8_t*)0x47dbee64c3508639 = t956;

    // 0x47dbee64c3508669: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t957;
    *(uint8_t*)0x47dbee64c3508639 = t957;

    // 0x47dbee64c350866b: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t958;
    *(uint8_t*)0x47dbee64c3508639 = t958;

    // 0x47dbee64c350866d: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t959;
    *(uint8_t*)0x47dbee64c3508639 = t959;

    // 0x47dbee64c350866f: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t960;
    *(uint8_t*)0x47dbee64c3508639 = t960;

    // 0x47dbee64c3508671: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t961;
    *(uint8_t*)0x47dbee64c3508639 = t961;

    // 0x47dbee64c3508673: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t962;
    *(uint8_t*)0x47dbee64c3508639 = t962;

    // 0x47dbee64c3508675: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t963;
    *(uint8_t*)0x47dbee64c3508639 = t963;

    // 0x47dbee64c3508677: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t964;
    *(uint8_t*)0x47dbee64c3508639 = t964;

    // 0x47dbee64c3508679: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t965;
    *(uint8_t*)0x47dbee64c3508639 = t965;

    // 0x47dbee64c350867b: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t966;
    *(uint8_t*)0x47dbee64c3508639 = t966;

    // 0x47dbee64c350867d: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t967;
    *(uint8_t*)0x47dbee64c3508639 = t967;

    // 0x47dbee64c350867f: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t968;
    *(uint8_t*)0x47dbee64c3508639 = t968;

    // 0x47dbee64c3508681: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t969;
    *(uint8_t*)0x47dbee64c3508639 = t969;

    // 0x47dbee64c3508683: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t970;
    *(uint8_t*)0x47dbee64c3508639 = t970;

    // 0x47dbee64c3508685: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t971;
    *(uint8_t*)0x47dbee64c3508639 = t971;

    // 0x47dbee64c3508687: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t972;
    *(uint8_t*)0x47dbee64c3508639 = t972;

    // 0x47dbee64c3508689: add byte ptr [rax], al
    *(uint8_t*)0x47dbee64c3508639 = t973;
    *(uint8_t*)0x47dbee64c3508639 = t973;
```
