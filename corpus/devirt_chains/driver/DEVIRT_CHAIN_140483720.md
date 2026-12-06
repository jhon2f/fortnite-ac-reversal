# Devirtualized pseudocode — chain driver_140483720

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140483720` |
| seed | `0x2ad2bfcb2ad4cab7` |
| insns_emulated | `4000` |
| expected_insns | `1034` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc3e20ee417b3eabd` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2080 |
| raw mem_writes | 5839 |
| stmts after lifting | 4649 |
| constant-only writes before fold | 2784 |
| constant-only writes after fold  | 2784 |
| byte-stores coalesced | 251 |
| stmts killed by DCE | 2149 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.33 |

## Final register state (meta.final_regs)

```
   rax = 0xc3e20ee417b3dda7
   rcx = 0xa991e937b476d3ed
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xc3e20ee417b3eabf
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v2940 - v2857)
    t3 = (v2950 - v2863)
    t4 = (v2960 + v2952)
    t5 = zext<?>(v2970)
    t6 = concat(extract<63:8>(v2971), 0x1)
    t7 = (v2863 + v2857)
    t8 = (v2999 + v2995)
    t9 = (v2942 - v3232)
   t10 = (v3247 + v3239)
   t11 = (v3232 + v2857)
   t12 = (v3261 + v3257)
   t13 = (v2857 - v3201)
   t14 = (v3525 + v3518)
   t15 = (v3541 + v3533)
   t16 = (0x1c + v3015)
   t17 = (v3553 & v3551)
   t18 = (v3015 >> 0x2a)
   t19 = zext<?>(v3581)
   t20 = (v3582 << 0x2a)
   t21 = (v3555 - v3201)
   t22 = (v3597 + v3590)
   t23 = (v4006 ^ v4002)
   t24 = (v4008 * v4002)
   t25 = (v4019 >> 0x3c)
   t26 = (v4045 >> 0x20)
   t27 = zext<?>(v4056)
   t28 = (v4049 >> (zext<64>(extract<7:0>(v4021)) & 0x3f))
   t29 = (v4059 ^ v4015)
   t30 = (v4075 ^ v4073)
   t31 = (v4079 * v4073)
   t32 = (v4090 >> 0x3c)
   t33 = (v4099 >> 0x20)
   t34 = zext<?>(v4110)
   t35 = (v4103 >> (zext<64>(extract<7:0>(v4092)) & 0x3f))
   t36 = (v4066 * v4002)
   t37 = (v4126 ^ v4124)
   t38 = (v4128 * v4124)
   t39 = (v4139 >> 0x3c)
   t40 = (v4148 >> 0x20)
   t41 = zext<?>(v4159)
   t42 = (v4152 >> (zext<64>(extract<7:0>(v4141)) & 0x3f))
   t43 = (v4113 ^ v4086)
   t44 = (v4169 * v4073)
   t45 = (v4162 ^ v4135)
   t46 = (v4180 * v4124)
   t47 = (v4187 ^ v4120)
   t48 = (v4200 ^ v4198)
   t49 = (v4202 * v4198)
   t50 = (v4213 >> 0x3c)
   t51 = (v4222 >> 0x20)
   t52 = zext<?>(v4233)
   t53 = (v4226 >> (zext<64>(extract<7:0>(v4215)) & 0x3f))
   t54 = (v4243 ^ v4191)
   t55 = (v4236 ^ v4209)
   t56 = (v4252 * v4198)
   t57 = (v4259 ^ v4120)
   t58 = (v4270 ^ v4263)
   t59 = (v4176 ^ v4120)
   t60 = (v4297 + v4279)
   t61 = (v4272 | v4245)
   t62 = concat(0x0, ((v4319 == 1) ? 0x1 : 0x0))
   t63 = (v4325 ^ v4323)
   t64 = (v4327 * v4323)
   t65 = (v4338 >> 0x3c)
   t66 = (v4347 >> 0x20)
   t67 = zext<?>(v4358)
   t68 = (v4351 >> (zext<64>(extract<7:0>(v4340)) & 0x3f))
   t69 = (v4361 ^ v4334)
   t70 = (v4368 * v4323)
   t71 = (v4375 ^ v4120)
   t72 = concat(0x0, ((v4394 == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v4400)
   t74 = (v4299 * v4408)
   t75 = (v4678 - v4637)
   t76 = (v4886 - v4893)
   t77 = (v4909 + v4901)
   t78 = (v5095 - v4931)
   t79 = (v5766 - v5768)
   t80 = (v5799 + v5791)
   t81 = (v5813 ^ v5809)
   t82 = (v5815 * v5809)
   t83 = (v5826 >> 0x3c)
   t84 = (v5854 >> 0xc)
   t85 = zext<?>(v5865)
   t86 = (v5858 >> (zext<64>(extract<7:0>(v5828)) & 0x3f))
   t87 = (v5868 ^ v5822)
   t88 = (v5884 ^ v5882)
   t89 = (v5886 * v5882)
   t90 = (v5897 >> 0x3c)
   t91 = (v5906 >> 0xc)
   t92 = zext<?>(v5917)
   t93 = (v5910 >> (zext<64>(extract<7:0>(v5899)) & 0x3f))
   t94 = (v5875 * v5809)
   t95 = (v5920 ^ v5893)
   t96 = (v5931 * v5882)
   t97 = (v5984 - v5976)
   t98 = (v5927 ^ v5938)
   t99 = concat(0x0, ((v6033 == 1) ? 0x1 : 0x0))
  t100 = (v6046 ^ v6044)
  t101 = (v6048 * v6044)
  t102 = (v6059 >> 0x3c)
  t103 = (v6068 >> 0xc)
  t104 = zext<?>(v6079)
  t105 = (v6072 >> (zext<64>(extract<7:0>(v6061)) & 0x3f))
  t106 = (v6082 ^ v6055)
  t107 = (v6089 * v6044)
  t108 = (v6096 ^ v5938)
  t109 = concat(0x0, ((v6122 == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v6126)
  t111 = (v6138 ^ v6136)
  t112 = (v6140 * v6136)
  t113 = (v6151 >> 0x3c)
  t114 = (v6160 >> 0xc)
  t115 = zext<?>(v6171)
  t116 = (v6164 >> (zext<64>(extract<7:0>(v6153)) & 0x3f))
  t117 = (v6174 ^ v6147)
  t118 = (v6181 * v6136)
  t119 = zext<?>(v6192)
  t120 = concat(extract<63:8>(v6193), (((v6033 == 1) ? 0x1 : 0x0) & ((v6122 == 1) ? 0x1 : 0x0)))
  t121 = concat(extract<63:8>(v6193), 0x0)
  t122 = (v6188 ^ v5938)
  t123 = concat(0x0, ((v6231 == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v6235)
  t125 = (v5811 ^ v6245)
  t126 = (v6247 * v6245)
  t127 = (v6258 >> 0x3c)
  t128 = (v6267 >> 0xc)
  t129 = zext<?>(v6278)
  t130 = (v6271 >> (zext<64>(extract<7:0>(v6260)) & 0x3f))
  t131 = (v6281 ^ v6254)
  t132 = (v6301 * v6245)
  t133 = (v6308 ^ v5938)
  t134 = (v6330 - v4923)
  t135 = (v6364 + v6356)
  t136 = (v5976 + v2831)
  t137 = (v6390 + v6382)
  t138 = -(v6451)
  t139 = (v6484 * v6486)
  t140 = (v6486 - v6476)
  t141 = (v6488 - v6476)
  t142 = concat(extract<63:8>(v6127), 0x8a)
  t143 = zext<?>(v6589)
  t144 = concat(extract<63:8>(v6590), 0x8b)
  t145 = concat(extract<63:8>(v6434), 0x1)
  t146 = (v6636 * v4401)
  t147 = (v6642 + v6638)
  t148 = (v6675 + v6667)
  t149 = (v6722 + v6714)
  t150 = zext<?>(v6797)
  t151 = concat(extract<63:8>(v6798), 0x8b)
  t152 = -(v6922)
  t153 = (v6979 * v6981)
  t154 = (v6981 - v6938)
  t155 = (v6983 - v6938)
  t156 = (v7078 + v4279)
  t157 = zext<?>(v7183)
  t158 = zext<?>(v7196)
  t159 = zext<?>(v7216)
  t160 = zext<?>(v7249)
  t161 = zext<?>(v7290)
  t162 = zext<?>(v7295)
  t163 = zext<?>(v7298)
  t164 = zext<?>(v7306)
  t165 = concat(extract<63:8>(v7296), (((v6033 == 1) ? 0x1 : 0x0) & ((v6231 == 1) ? 0x1 : 0x0)))
  t166 = concat(extract<63:8>(v7296), 0x0)
  t167 = zext<?>(v7339)
  t168 = (v7086 >> 0x10)
  t169 = (v7374 - v7367)
  t170 = (v7424 - v7393)
  t171 = (v7446 - v7438)
  t172 = -(v7438)
  t173 = (v7492 + v7484)
  t174 = (v7506 >> 0x20)
  t175 = (v7539 + v6312)
  t176 = zext<?>(v7555)
  t177 = (v7547 >> 0x10)
  t178 = (v7582 + v7575)
  t179 = (v7659 * v4401)
  t180 = (v7675 + v7667)
  t181 = (v7697 + v7689)
  t182 = (v7719 + v7711)
  t183 = (v7661 + v3058)
  t184 = (v7789 + v7781)
  t185 = (v7791 + v6426)
  t186 = (v7983 * v7981)
  t187 = (v7989 >> 0x20)
  t188 = (v7998 >> 0x3c)
  t189 = (v8007 >> (zext<64>(extract<7:0>(v8000)) & 0x3f))
  t190 = (v8909 - v8885)
  t191 = (v8930 - v8900)
  t192 = (v8940 + v8932)
  t193 = (v9294 - v9292)
  t194 = (v8900 + v9296)
  t195 = (v9312 + v9304)
  t196 = (v9361 + v9296)
  t197 = (v9370 - v9336)
  t198 = (v9386 + v9378)
  t199 = (v9336 + v9292)
  t200 = (v9628 + v9296)
  t201 = (v9637 - v9645)
  t202 = (v9657 + v9649)
  t203 = (v10048 + v10040)
  t204 = (v10179 - v10187)
  t205 = (v10031 + v10187)
  t206 = (v10217 + v10205)
  t207 = (v11238 * v9438)
  t208 = (v11246 ^ v11244)
  t209 = (v11248 * v11244)
  t210 = (v11259 >> 0x3c)
  t211 = (v11268 >> 0x28)
  t212 = zext<?>(v11281)
  t213 = (v11274 >> (zext<64>(extract<7:0>(v11261)) & 0x3f))
  t214 = (v11284 ^ v11255)
  t215 = (v11291 * v11244)
  t216 = (v11304 ^ v11302)
  t217 = (v11306 * v11302)
  t218 = (v11317 >> 0x3c)
  t219 = (v11326 >> 0x28)
  t220 = zext<?>(v11337)
  t221 = (v11330 >> (zext<64>(extract<7:0>(v11319)) & 0x3f))
  t222 = (v11340 ^ v11313)
  t223 = (v11347 * v11302)
  t224 = (v11298 ^ v11354)
  t225 = (v11365 ^ v11358)
  t226 = (v11376 ^ v11374)
  t227 = (v11378 * v11374)
  t228 = (v11389 >> 0x3c)
  t229 = (v11398 >> 0x28)
  t230 = zext<?>(v11409)
  t231 = (v11402 >> (zext<64>(extract<7:0>(v11391)) & 0x3f))
  t232 = (v11412 ^ v11385)
  t233 = (v11419 * v11374)
  t234 = (v11426 ^ v11354)
  t235 = (v11437 ^ v11430)
  t236 = (v11439 | v11367)
  t237 = concat(extract<63:8>(v11562), ((v11567 == 1) ? 0x1 : 0x0))
  t238 = (v11573 ^ v11571)
  t239 = (v11575 * v11571)
  t240 = (v11586 >> 0x3c)
  t241 = (v11595 >> 0x28)
  t242 = zext<?>(v11606)
  t243 = (v11599 >> (zext<64>(extract<7:0>(v11588)) & 0x3f))
  t244 = (v11609 ^ v11582)
  t245 = (v11616 * v11571)
  t246 = concat(0x0, (0x1 & ((v11567 == 1) ? 0x1 : 0x0)))
  t247 = (v11623 ^ v11354)
  t248 = concat(0x0, ((v11656 == 1) ? 0x1 : 0x0))
  t249 = zext<?>(v11663)
  t250 = (v11240 ^ v11666)
  t251 = (v11668 * v11666)
  t252 = (v11679 >> 0x3c)
  t253 = (v11688 >> 0x28)
  t254 = zext<?>(v11699)
  t255 = (v11692 >> (zext<64>(extract<7:0>(v11681)) & 0x3f))
  t256 = zext<?>(v11709)
  t257 = (v11702 ^ v11675)
  t258 = (v11728 * v11666)
  t259 = (v11735 ^ v11354)
  t260 = (v11759 - v11478)
  t261 = (v11785 + v11777)
  t262 = (v11787 * v11710)
  t263 = (v11875 + v11502)
  t264 = (v11896 - v11888)
  t265 = (v12379 - v11860)
  t266 = (v12387 - v12083)
  t267 = (v12403 + v12395)
  t268 = (v12415 + v11875)
  t269 = (v12423 + v12083)
  t270 = (v12439 + v12431)
  t271 = (v12514 * v12516)
  t272 = (v12535 * v12516)
  t273 = (v12548 * v12546)
  t274 = (v12550 + v12518)
  t275 = (v12562 * v12516)
  t276 = (v12542 * v12512)
  t277 = (v12516 * v12546)
  t278 = (v12568 + v12576)
  t279 = (v12580 + v12576)
  t280 = (v12554 + v12602)
  t281 = (v12592 - v12602)
  t282 = -(v12651)
  t283 = (v12667 * v12651)
  t284 = (v12669 - v12663)
  t285 = (v12673 * v12528)
  t286 = (v12681 + v12663)
  t287 = (v12651 + v12685)
  t288 = -(v12685)
  t289 = (v12729 + v12693)
  t290 = (v12752 - v12754)
  t291 = (v12770 * v12754)
  t292 = (v12776 * v12754)
  t293 = (v12764 + v12754)
  t294 = (v12772 - v12764)
  t295 = (v12778 - v12796)
  t296 = (v12812 * v12526)
  t297 = (v12796 + v12820)
  t298 = (v12804 + v12820)
  t299 = -(v12824)
  t300 = (v12832 + v12848)
  t301 = (v12919 | v12528)
  t302 = (v12926 * v12879)
  t303 = (v12933 + v12939)
  t304 = -(v13177)
  t305 = (v13197 * v13177)
  t306 = (v13199 - v13193)
  t307 = (v13203 * v12528)
  t308 = (v13177 + v13193)
  t309 = (v13193 + v13211)
  t310 = (v13211 + v13215)
  t311 = (v13181 - v13223)
  t312 = (v13223 + v13247)
  t313 = (v13231 + v13247)
  t314 = -(v13251)
  t315 = (v11739 + v12319)
  t316 = (v13339 - v13311)
  t317 = (v13357 + v13349)
  t318 = (v13359 * v11710)
  t319 = (v13383 + v13399)
  t320 = (v13391 - v13399)
  t321 = (v13419 + v13411)
  t322 = (v13441 + v8885)
  t323 = (v13451 - v13443)
  t324 = (v13463 + v13453)
  t325 = (v13485 - v13477)
  t326 = (v13495 + v13477)
  t327 = (v13497 + v13505)
  t328 = (v14003 * v11710)
  t329 = (v13993 - v14011)
  t330 = (v14023 + v14015)
  t331 = (v14015 - v14033)
  t332 = (v14045 + v14037)
  t333 = (v14083 + v14011)
  t334 = (v14091 + v14033)
  t335 = (v14115 + v14107)
  t336 = (v14117 + v13630)
  t337 = (v14353 * v14351)
  t338 = (v14359 >> 0x20)
  t339 = (v14368 >> 0x3c)
  t340 = (v14361 >> (zext<64>(extract<7:0>(v14370)) & 0x3f))
  t341 = (v14377 ^ v14355)
  t342 = (v14384 * v14351)
  t343 = (v14391 ^ v14343)
  t344 = (v14349 * v14395)
  t345 = (v14343 ^ v14347)
  t346 = (v14416 ^ v14412)
  t347 = (v14395 * v14345)
  t348 = (v14434 - v14430)
  t349 = extract<63:56>(v2048)
  t350 = extract<55:48>(v2048)
  t351 = extract<47:40>(v2048)
  t352 = extract<39:32>(v2048)
  t353 = extract<31:24>(v2048)
  t354 = extract<23:16>(v2048)
  t355 = extract<15:8>(v2048)
  t356 = extract<63:56>(v2050)
  t357 = extract<55:48>(v2050)
  t358 = extract<47:40>(v2050)
  t359 = extract<39:32>(v2050)
  t360 = extract<31:24>(v2050)
  t361 = extract<23:16>(v2050)
  t362 = extract<15:8>(v2050)
  t363 = extract<63:56>(v2054)
  t364 = extract<55:48>(v2054)
  t365 = extract<47:40>(v2054)
  t366 = extract<39:32>(v2054)
  t367 = extract<31:24>(v2054)
  t368 = extract<23:16>(v2054)
  t369 = extract<15:8>(v2054)
  t370 = extract<63:56>(v2058)
  t371 = extract<55:48>(v2058)
  t372 = extract<47:40>(v2058)
  t373 = extract<39:32>(v2058)
  t374 = extract<31:24>(v2058)
  t375 = extract<23:16>(v2058)
  t376 = extract<15:8>(v2058)
  t377 = extract<63:56>(v2056)
  t378 = extract<55:48>(v2056)
  t379 = extract<47:40>(v2056)
  t380 = extract<39:32>(v2056)
  t381 = extract<31:24>(v2056)
  t382 = extract<23:16>(v2056)
  t383 = extract<15:8>(v2056)
  t384 = extract<63:56>(v2051)
  t385 = extract<55:48>(v2051)
  t386 = extract<47:40>(v2051)
  t387 = extract<39:32>(v2051)
  t388 = extract<31:24>(v2051)
  t389 = extract<23:16>(v2051)
  t390 = extract<15:8>(v2051)
  t391 = extract<63:56>(v2053)
  t392 = extract<55:48>(v2053)
  t393 = extract<47:40>(v2053)
  t394 = extract<39:32>(v2053)
  t395 = extract<31:24>(v2053)
  t396 = extract<23:16>(v2053)
  t397 = extract<15:8>(v2053)
  t398 = extract<63:56>(v2055)
  t399 = extract<55:48>(v2055)
  t400 = extract<47:40>(v2055)
  t401 = extract<39:32>(v2055)
  t402 = extract<31:24>(v2055)
  t403 = extract<23:16>(v2055)
  t404 = extract<15:8>(v2055)
  t405 = extract<63:56>(v2057)
  t406 = extract<55:48>(v2057)
  t407 = extract<47:40>(v2057)
  t408 = extract<39:32>(v2057)
  t409 = extract<31:24>(v2057)
  t410 = extract<23:16>(v2057)
  t411 = extract<15:8>(v2057)
  t412 = extract<63:56>(v2403)
  t413 = extract<55:48>(v2403)
  t414 = extract<47:40>(v2403)
  t415 = extract<39:32>(v2403)
  t416 = extract<31:24>(v2403)
  t417 = extract<23:16>(v2403)
  t418 = extract<15:8>(v2403)
  t419 = extract<63:56>(v2059)
  t420 = extract<55:48>(v2059)
  t421 = extract<47:40>(v2059)
  t422 = extract<39:32>(v2059)
  t423 = extract<31:24>(v2059)
  t424 = extract<23:16>(v2059)
  t425 = extract<15:8>(v2059)
  t426 = extract<63:56>(v2049)
  t427 = extract<55:48>(v2049)
  t428 = extract<47:40>(v2049)
  t429 = extract<39:32>(v2049)
  t430 = extract<31:24>(v2049)
  t431 = extract<23:16>(v2049)
  t432 = extract<15:8>(v2049)
  t433 = extract<63:56>(v2844)
  t434 = extract<55:48>(v2844)
  t435 = extract<47:40>(v2844)
  t436 = extract<39:32>(v2844)
  t437 = extract<31:24>(v2844)
  t438 = extract<23:16>(v2844)
  t439 = extract<15:8>(v2844)
  t440 = extract<31:0>(v2934)
  t441 = extract<63:56>(v3030)
  t442 = extract<55:48>(v3030)
  t443 = extract<47:40>(v3030)
  t444 = extract<39:32>(v3030)
  t445 = extract<31:24>(v3030)
  t446 = extract<23:16>(v3030)
  t447 = extract<15:8>(v3030)
  t448 = extract<63:56>(v3043)
  t449 = extract<55:48>(v3043)
  t450 = extract<47:40>(v3043)
  t451 = extract<39:32>(v3043)
  t452 = extract<31:24>(v3043)
  t453 = extract<23:16>(v3043)
  t454 = extract<15:8>(v3043)
  t455 = extract<63:56>(v3084)
  t456 = extract<55:48>(v3084)
  t457 = extract<47:40>(v3084)
  t458 = extract<39:32>(v3084)
  t459 = extract<31:24>(v3084)
  t460 = extract<23:16>(v3084)
  t461 = extract<15:8>(v3084)
  t462 = extract<63:56>(v3097)
  t463 = extract<55:48>(v3097)
  t464 = extract<47:40>(v3097)
  t465 = extract<39:32>(v3097)
  t466 = extract<31:24>(v3097)
  t467 = extract<23:16>(v3097)
  t468 = extract<15:8>(v3097)
  t469 = (v3555 - 0x1c)
  t470 = (extract<31:0>(v3566) + zext<?>(v3575))
  t471 = extract<31:0>(v4021)
  t472 = extract<31:0>(v4092)
  t473 = extract<31:0>(v4141)
  t474 = extract<31:0>(v4215)
  t475 = extract<63:56>(v4279)
  t476 = extract<55:48>(v4279)
  t477 = extract<47:40>(v4279)
  t478 = extract<39:32>(v4279)
  t479 = extract<31:24>(v4279)
  t480 = extract<23:16>(v4279)
  t481 = extract<15:8>(v4279)
  t482 = extract<31:0>(v4340)
  t483 = (v4379 - v4386)
  t484 = (extract<31:0>(v4398) & extract<31:0>(v4321))
  t485 = extract<63:56>(v4401)
  t486 = extract<55:48>(v4401)
  t487 = extract<47:40>(v4401)
  t488 = extract<39:32>(v4401)
  t489 = extract<31:24>(v4400)
  t490 = extract<23:16>(v4400)
  t491 = extract<15:8>(v4400)
  t492 = extract<63:56>(v4923)
  t493 = extract<55:48>(v4923)
  t494 = extract<47:40>(v4923)
  t495 = extract<39:32>(v4923)
  t496 = extract<31:24>(v4923)
  t497 = extract<23:16>(v4923)
  t498 = extract<15:8>(v4923)
  t499 = extract<31:0>(v5828)
  t500 = extract<31:0>(v5899)
  t501 = (v6011 - v6018)
  t502 = ((v6033 == 1) ? 0x1 : 0x0)
  t503 = extract<31:0>(v6035)
  t504 = extract<31:0>(v6061)
  t505 = (v6100 - v6107)
  t506 = extract<31:0>(v6124)
  t507 = extract<31:0>(v6153)
  t508 = (v6209 - v6216)
  t509 = extract<31:0>(v6233)
  t510 = ((v6231 == 1) ? 0x1 : 0x0)
  t511 = extract<31:0>(v6260)
  t512 = extract<63:56>(v6312)
  t513 = extract<55:48>(v6312)
  t514 = extract<47:40>(v6312)
  t515 = extract<39:32>(v6312)
  t516 = extract<31:24>(v6312)
  t517 = extract<23:16>(v6312)
  t518 = extract<15:8>(v6312)
  t519 = extract<63:56>(v6426)
  t520 = extract<55:48>(v6426)
  t521 = extract<47:40>(v6426)
  t522 = extract<39:32>(v6426)
  t523 = extract<31:24>(v6426)
  t524 = extract<23:16>(v6426)
  t525 = extract<15:8>(v6426)
  t526 = extract<31:0>(v6587)
  t527 = extract<63:56>(v6434)
  t528 = extract<55:48>(v6434)
  t529 = extract<47:40>(v6434)
  t530 = extract<39:32>(v6434)
  t531 = extract<31:24>(v6434)
  t532 = extract<23:16>(v6434)
  t533 = extract<15:8>(v6434)
  t534 = extract<63:56>(v6571)
  t535 = extract<55:48>(v6571)
  t536 = extract<47:40>(v6571)
  t537 = extract<39:32>(v6571)
  t538 = extract<31:24>(v6571)
  t539 = extract<23:16>(v6571)
  t540 = extract<15:8>(v6571)
  t541 = extract<63:56>(v6778)
  t542 = extract<55:48>(v6778)
  t543 = extract<47:40>(v6778)
  t544 = extract<39:32>(v6778)
  t545 = extract<31:24>(v6778)
  t546 = extract<23:16>(v6778)
  t547 = extract<15:8>(v6778)
  t548 = extract<63:56>(v6960)
  t549 = extract<55:48>(v6960)
  t550 = extract<47:40>(v6960)
  t551 = extract<39:32>(v6960)
  t552 = extract<31:24>(v6960)
  t553 = extract<23:16>(v6960)
  t554 = extract<15:8>(v6960)
  t555 = extract<63:56>(v7055)
  t556 = extract<55:48>(v7055)
  t557 = extract<47:40>(v7055)
  t558 = extract<39:32>(v7055)
  t559 = extract<31:24>(v7055)
  t560 = extract<23:16>(v7055)
  t561 = extract<15:8>(v7055)
  t562 = (0x403e9af2 - extract<31:0>(v7086))
  t563 = extract<31:0>(v7086)
  t564 = (0x73fc - v7196)
  t565 = (0xbf10dc53 - v7196)
  t566 = (v7290 & v7295)
  t567 = (0x6d98 - v7196)
  t568 = extract<15:8>(v7086)
  t569 = extract<15:0>(v7086)
  t570 = extract<31:24>(v7506)
  t571 = extract<23:16>(v7506)
  t572 = extract<15:8>(v7506)
  t573 = extract<7:0>(v7506)
  t574 = extract<31:0>(v7506)
  t575 = extract<15:8>(v7523)
  t576 = extract<7:0>(v7523)
  t577 = extract<15:0>(v7523)
  t578 = extract<31:0>((0xffffffffffffb18b + v7547))
  t579 = extract<63:56>(v7869)
  t580 = extract<55:48>(v7869)
  t581 = extract<47:40>(v7869)
  t582 = extract<39:32>(v7869)
  t583 = extract<31:24>(v7869)
  t584 = extract<23:16>(v7869)
  t585 = extract<15:8>(v7869)
  t586 = extract<63:56>(v7845)
  t587 = extract<55:48>(v7845)
  t588 = extract<47:40>(v7845)
  t589 = extract<39:32>(v7845)
  t590 = extract<31:24>(v7845)
  t591 = extract<15:8>(v7845)
  t592 = extract<63:56>(v7853)
  t593 = extract<55:48>(v7853)
  t594 = extract<47:40>(v7853)
  t595 = extract<39:32>(v7853)
  t596 = extract<31:24>(v7853)
  t597 = extract<23:16>(v7853)
  t598 = extract<15:8>(v7853)
  t599 = extract<63:56>(v7885)
  t600 = extract<55:48>(v7885)
  t601 = extract<47:40>(v7885)
  t602 = extract<39:32>(v7885)
  t603 = extract<31:24>(v7885)
  t604 = extract<23:16>(v7885)
  t605 = extract<15:8>(v7885)
  t606 = extract<63:56>(v7883)
  t607 = extract<55:48>(v7883)
  t608 = extract<47:40>(v7883)
  t609 = extract<39:32>(v7883)
  t610 = extract<31:24>(v7883)
  t611 = extract<23:16>(v7883)
  t612 = extract<15:8>(v7883)
  t613 = extract<63:56>(v8000)
  t614 = extract<55:48>(v8000)
  t615 = extract<47:40>(v8000)
  t616 = extract<39:32>(v8000)
  t617 = extract<31:24>(v8000)
  t618 = extract<23:16>(v8000)
  t619 = extract<15:8>(v8000)
  t620 = extract<63:56>(v7985)
  t621 = extract<55:48>(v7985)
  t622 = extract<47:40>(v7985)
  t623 = extract<39:32>(v7985)
  t624 = extract<31:24>(v7985)
  t625 = extract<23:16>(v7985)
  t626 = extract<15:8>(v7985)
  t627 = extract<63:56>(v8042)
  t628 = extract<55:48>(v8042)
  t629 = extract<47:40>(v8042)
  t630 = extract<39:32>(v8042)
  t631 = extract<31:24>(v8042)
  t632 = extract<23:16>(v8042)
  t633 = extract<15:8>(v8042)
  t634 = extract<63:56>(v8039)
  t635 = extract<55:48>(v8039)
  t636 = extract<47:40>(v8039)
  t637 = extract<39:32>(v8039)
  t638 = extract<31:24>(v8039)
  t639 = extract<23:16>(v8039)
  t640 = extract<15:8>(v8039)
  t641 = extract<63:56>(v8033)
  t642 = extract<55:48>(v8033)
  t643 = extract<47:40>(v8033)
  t644 = extract<39:32>(v8033)
  t645 = extract<31:24>(v8033)
  t646 = extract<23:16>(v8033)
  t647 = extract<15:8>(v8033)
  t648 = extract<63:56>(v7863)
  t649 = extract<55:48>(v7863)
  t650 = extract<47:40>(v7863)
  t651 = extract<39:32>(v7863)
  t652 = extract<31:24>(v7863)
  t653 = extract<23:16>(v7863)
  t654 = extract<15:8>(v7863)
  t655 = extract<63:56>(v7867)
  t656 = extract<55:48>(v7867)
  t657 = extract<47:40>(v7867)
  t658 = extract<39:32>(v7867)
  t659 = extract<31:24>(v7867)
  t660 = extract<23:16>(v7867)
  t661 = extract<15:8>(v7867)
  t662 = extract<63:56>(v8045)
  t663 = extract<55:48>(v8045)
  t664 = extract<47:40>(v8045)
  t665 = extract<39:32>(v8045)
  t666 = extract<31:24>(v8045)
  t667 = extract<23:16>(v8045)
  t668 = extract<15:8>(v8045)
  t669 = extract<63:56>(v7875)
  t670 = extract<55:48>(v7875)
  t671 = extract<47:40>(v7875)
  t672 = extract<39:32>(v7875)
  t673 = extract<31:24>(v7875)
  t674 = extract<23:16>(v7875)
  t675 = extract<15:8>(v7875)
  t676 = extract<63:56>(v8393)
  t677 = extract<55:48>(v8393)
  t678 = extract<47:40>(v8393)
  t679 = extract<39:32>(v8393)
  t680 = extract<31:24>(v8393)
  t681 = extract<23:16>(v8393)
  t682 = extract<15:8>(v8393)
  t683 = extract<63:56>(v8036)
  t684 = extract<55:48>(v8036)
  t685 = extract<47:40>(v8036)
  t686 = extract<39:32>(v8036)
  t687 = extract<31:24>(v8036)
  t688 = extract<23:16>(v8036)
  t689 = extract<15:8>(v8036)
  t690 = extract<63:56>(v7889)
  t691 = extract<55:48>(v7889)
  t692 = extract<47:40>(v7889)
  t693 = extract<39:32>(v7889)
  t694 = extract<31:24>(v7889)
  t695 = extract<23:16>(v7889)
  t696 = extract<15:8>(v7889)
  t697 = extract<63:56>(v8885)
  t698 = extract<55:48>(v8885)
  t699 = extract<47:40>(v8885)
  t700 = extract<39:32>(v8885)
  t701 = extract<31:24>(v8885)
  t702 = extract<23:16>(v8885)
  t703 = extract<15:8>(v8885)
  t704 = extract<63:56>(v8911)
  t705 = extract<55:48>(v8911)
  t706 = extract<47:40>(v8911)
  t707 = extract<39:32>(v8911)
  t708 = extract<31:24>(v8911)
  t709 = extract<23:16>(v8911)
  t710 = extract<15:8>(v8911)
  t711 = extract<63:56>(v9425)
  t712 = extract<55:48>(v9425)
  t713 = extract<47:40>(v9425)
  t714 = extract<39:32>(v9425)
  t715 = extract<31:24>(v9425)
  t716 = extract<23:16>(v9425)
  t717 = extract<15:8>(v9425)
  t718 = extract<63:56>(v9438)
  t719 = extract<55:48>(v9438)
  t720 = extract<47:40>(v9438)
  t721 = extract<39:32>(v9438)
  t722 = extract<31:24>(v9438)
  t723 = extract<23:16>(v9438)
  t724 = extract<15:8>(v9438)
  t725 = extract<63:56>(v9490)
  t726 = extract<55:48>(v9490)
  t727 = extract<47:40>(v9490)
  t728 = extract<39:32>(v9490)
  t729 = extract<31:24>(v9490)
  t730 = extract<23:16>(v9490)
  t731 = extract<15:8>(v9490)
  t732 = extract<63:56>(v9529)
  t733 = extract<55:48>(v9529)
  t734 = extract<47:40>(v9529)
  t735 = extract<39:32>(v9529)
  t736 = extract<31:24>(v9529)
  t737 = extract<23:16>(v9529)
  t738 = extract<15:8>(v9529)
  t739 = extract<63:56>(v10225)
  t740 = extract<55:48>(v10225)
  t741 = extract<47:40>(v10225)
  t742 = extract<39:32>(v10225)
  t743 = extract<31:24>(v10225)
  t744 = extract<23:16>(v10225)
  t745 = extract<15:8>(v10225)
  t746 = extract<31:0>(v11261)
  t747 = extract<31:0>(v11319)
  t748 = extract<31:0>(v11391)
  t749 = extract<31:0>(v11588)
  t750 = (v11634 - v11641)
  t751 = (0x1 & ((v11567 == 1) ? 0x1 : 0x0))
  t752 = zext<?>(v11662)
  t753 = extract<31:0>(v11681)
  t754 = (extract<31:0>(v11660) & v11663)
  t755 = extract<63:56>(v11710)
  t756 = extract<55:48>(v11710)
  t757 = extract<47:40>(v11710)
  t758 = extract<39:32>(v11710)
  t759 = extract<31:24>(v11709)
  t760 = extract<23:16>(v11709)
  t761 = extract<15:8>(v11709)
  t762 = extract<63:56>(v11739)
  t763 = extract<55:48>(v11739)
  t764 = extract<47:40>(v11739)
  t765 = extract<39:32>(v11739)
  t766 = extract<31:24>(v11739)
  t767 = extract<23:16>(v11739)
  t768 = extract<15:8>(v11739)
  t769 = extract<63:56>(v11860)
  t770 = extract<55:48>(v11860)
  t771 = extract<47:40>(v11860)
  t772 = extract<39:32>(v11860)
  t773 = extract<31:24>(v11860)
  t774 = extract<23:16>(v11860)
  t775 = extract<15:8>(v11860)
  t776 = extract<63:56>(v11875)
  t777 = extract<55:48>(v11875)
  t778 = extract<47:40>(v11875)
  t779 = extract<39:32>(v11875)
  t780 = extract<31:24>(v11875)
  t781 = extract<23:16>(v11875)
  t782 = extract<15:8>(v11875)
  t783 = extract<63:56>((v11739 + v12319))
  t784 = extract<55:48>((v11739 + v12319))
  t785 = extract<47:40>((v11739 + v12319))
  t786 = extract<39:32>((v11739 + v12319))
  t787 = extract<31:24>((v11739 + v12319))
  t788 = extract<23:16>((v11739 + v12319))
  t789 = extract<15:8>((v11739 + v12319))
  t790 = extract<63:56>(v12453)
  t791 = extract<55:48>(v12453)
  t792 = extract<47:40>(v12453)
  t793 = extract<39:32>(v12453)
  t794 = extract<31:24>(v12453)
  t795 = extract<23:16>(v12453)
  t796 = extract<15:8>(v12453)
  t797 = extract<63:56>(v12626)
  t798 = extract<55:48>(v12626)
  t799 = extract<47:40>(v12626)
  t800 = extract<39:32>(v12626)
  t801 = extract<31:24>(v12626)
  t802 = extract<23:16>(v12626)
  t803 = extract<15:8>(v12626)
  t804 = extract<63:56>(v12733)
  t805 = extract<55:48>(v12733)
  t806 = extract<47:40>(v12733)
  t807 = extract<39:32>(v12733)
  t808 = extract<31:24>(v12733)
  t809 = extract<23:16>(v12733)
  t810 = extract<15:8>(v12733)
  t811 = extract<63:56>(v12852)
  t812 = extract<55:48>(v12852)
  t813 = extract<47:40>(v12852)
  t814 = extract<39:32>(v12852)
  t815 = extract<31:24>(v12852)
  t816 = extract<23:16>(v12852)
  t817 = extract<15:8>(v12852)
  t818 = extract<63:56>(v13630)
  t819 = extract<55:48>(v13630)
  t820 = extract<47:40>(v13630)
  t821 = extract<39:32>(v13630)
  t822 = extract<31:24>(v13630)
  t823 = extract<23:16>(v13630)
  t824 = extract<15:8>(v13630)
  t825 = extract<63:56>(v13643)
  t826 = extract<55:48>(v13643)
  t827 = extract<47:40>(v13643)
  t828 = extract<39:32>(v13643)
  t829 = extract<31:24>(v13643)
  t830 = extract<23:16>(v13643)
  t831 = extract<15:8>(v13643)
  t832 = extract<63:56>(v13656)
  t833 = extract<55:48>(v13656)
  t834 = extract<47:40>(v13656)
  t835 = extract<39:32>(v13656)
  t836 = extract<31:24>(v13656)
  t837 = extract<23:16>(v13656)
  t838 = extract<15:8>(v13656)
  t839 = extract<63:56>(v13669)
  t840 = extract<55:48>(v13669)
  t841 = extract<47:40>(v13669)
  t842 = extract<39:32>(v13669)
  t843 = extract<31:24>(v13669)
  t844 = extract<23:16>(v13669)
  t845 = extract<15:8>(v13669)
  t846 = extract<63:56>(v12943)
  t847 = extract<55:48>(v12943)
  t848 = extract<47:40>(v12943)
  t849 = extract<39:32>(v12943)
  t850 = extract<31:24>(v12943)
  t851 = extract<23:16>(v12943)
  t852 = extract<15:8>(v12943)
  t853 = extract<63:56>(v13281)
  t854 = extract<55:48>(v13281)
  t855 = extract<47:40>(v13281)
  t856 = extract<39:32>(v13281)
  t857 = extract<31:24>(v13281)
  t858 = extract<23:16>(v13281)
  t859 = extract<15:8>(v13281)
  t860 = extract<63:56>(v13433)
  t861 = extract<55:48>(v13433)
  t862 = extract<47:40>(v13433)
  t863 = extract<39:32>(v13433)
  t864 = extract<31:24>(v13433)
  t865 = extract<23:16>(v13433)
  t866 = extract<15:8>(v13433)
  t867 = extract<63:56>(v13509)
  t868 = extract<55:48>(v13509)
  t869 = extract<47:40>(v13509)
  t870 = extract<39:32>(v13509)
  t871 = extract<31:24>(v13509)
  t872 = extract<23:16>(v13509)
  t873 = extract<15:8>(v13509)
  t874 = extract<63:56>(v14195)
  t875 = extract<55:48>(v14195)
  t876 = extract<47:40>(v14195)
  t877 = extract<39:32>(v14195)
  t878 = extract<31:24>(v14195)
  t879 = extract<23:16>(v14195)
  t880 = extract<15:8>(v14195)
  t881 = extract<63:56>(v14171)
  t882 = extract<55:48>(v14171)
  t883 = extract<47:40>(v14171)
  t884 = extract<39:32>(v14171)
  t885 = extract<31:24>(v14171)
  t886 = extract<15:8>(v14171)
  t887 = extract<63:56>(v14193)
  t888 = extract<55:48>(v14193)
  t889 = extract<47:40>(v14193)
  t890 = extract<39:32>(v14193)
  t891 = extract<31:24>(v14193)
  t892 = extract<23:16>(v14193)
  t893 = extract<15:8>(v14193)
  t894 = extract<63:56>(v14179)
  t895 = extract<55:48>(v14179)
  t896 = extract<47:40>(v14179)
  t897 = extract<39:32>(v14179)
  t898 = extract<31:24>(v14179)
  t899 = extract<23:16>(v14179)
  t900 = extract<15:8>(v14179)
  t901 = extract<63:56>(v14211)
  t902 = extract<55:48>(v14211)
  t903 = extract<47:40>(v14211)
  t904 = extract<39:32>(v14211)
  t905 = extract<31:24>(v14211)
  t906 = extract<23:16>(v14211)
  t907 = extract<15:8>(v14211)
  t908 = extract<63:56>(v14201)
  t909 = extract<55:48>(v14201)
  t910 = extract<47:40>(v14201)
  t911 = extract<39:32>(v14201)
  t912 = extract<31:24>(v14201)
  t913 = extract<23:16>(v14201)
  t914 = extract<15:8>(v14201)
  t915 = extract<63:56>(v14209)
  t916 = extract<55:48>(v14209)
  t917 = extract<47:40>(v14209)
  t918 = extract<39:32>(v14209)
  t919 = extract<31:24>(v14209)
  t920 = extract<23:16>(v14209)
  t921 = extract<15:8>(v14209)
  t922 = extract<7:0>(v14436)
  t923 = (0x2 * extract<7:0>(v14436))
  t924 = (0x3 * extract<7:0>(v14436))
  t925 = (0x4 * extract<7:0>(v14436))
  t926 = (0x5 * extract<7:0>(v14436))
  t927 = (0x6 * extract<7:0>(v14436))
  t928 = (0x7 * extract<7:0>(v14436))
  t929 = (0x8 * extract<7:0>(v14436))
  t930 = (0x9 * extract<7:0>(v14436))
  t931 = (0xa * extract<7:0>(v14436))
  t932 = (0xb * extract<7:0>(v14436))
  t933 = (0xc * extract<7:0>(v14436))
  t934 = (0xd * extract<7:0>(v14436))
  t935 = (0xe * extract<7:0>(v14436))
  t936 = (0xf * extract<7:0>(v14436))
  t937 = (0x10 * extract<7:0>(v14436))
  t938 = (0x11 * extract<7:0>(v14436))
  t939 = (0x12 * extract<7:0>(v14436))
  t940 = (0x13 * extract<7:0>(v14436))
  t941 = (0x14 * extract<7:0>(v14436))
  t942 = (0x15 * extract<7:0>(v14436))
  t943 = (0x16 * extract<7:0>(v14436))
  t944 = (0x17 * extract<7:0>(v14436))
  t945 = (0x18 * extract<7:0>(v14436))
  t946 = (0x19 * extract<7:0>(v14436))
  t947 = (0x1a * extract<7:0>(v14436))
  t948 = (0x1b * extract<7:0>(v14436))
  t949 = (0x1c * extract<7:0>(v14436))
  t950 = (0x1d * extract<7:0>(v14436))
  t951 = (0x1e * extract<7:0>(v14436))
  t952 = (0x1f * extract<7:0>(v14436))
  t953 = (0x20 * extract<7:0>(v14436))
  t954 = (0x21 * extract<7:0>(v14436))
  t955 = (0x22 * extract<7:0>(v14436))
  t956 = (0x23 * extract<7:0>(v14436))
  t957 = (0x24 * extract<7:0>(v14436))
  t958 = (0x25 * extract<7:0>(v14436))
  t959 = (0x26 * extract<7:0>(v14436))
  t960 = (0x27 * extract<7:0>(v14436))
  t961 = (0x28 * extract<7:0>(v14436))
  t962 = (0x29 * extract<7:0>(v14436))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140ed9028: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140cf5ed4: mov rbp, rsp
    rbp = v2809;

    // 0x140cf5ede: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140cf5ee6: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140cf5eef: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140cf5ef7: mov r13, qword ptr [r12 + 0x1b0]
    r13 = v2770;

    // 0x140cf5f30: mov r10, rsi
    r10 = v2901;

    // 0x140cf5f54: setb bl
    rbx = t1;

    // 0x140cf5f61: sub rsi, rax
    rsi = t2;

    // 0x140cf5f64: mov rcx, rsi
    rcx = v2942;

    // 0x140cf5f67: sub rcx, r8
    rcx = t3;

    // 0x140cf5f74: add rdx, rcx
    rdx = t4;

    // 0x140cf5f77: mov ecx, ebx
    rcx = t5;

    // 0x140cf5f79: or cl, r10b
    rcx = t6;

    // 0x140cf5f7c: mov rdi, r10
    rdi = v2903;

    // 0x140cf5f8a: imul rdx, r10
    rdx = v2962;

    // 0x140cf5f8e: add r8, rax
    r8 = t7;

    // 0x140cf5f91: add r8, rdx
    r8 = t8;

    // 0x140cf5f94: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140cf5fa2: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140cf5fab: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140cf5fb7: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140cf5fbf: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x140cf5fce: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x140cf5fdd: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x140cf5fec: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x140cf5ffb: mov r11, qword ptr [r12 + 0x198]
    r11 = v2729;

    // 0x140cf600a: mov r9, qword ptr [r12 + 0x1a8]
    r9 = v2755;

    // 0x140cf603c: mov r8, r14
    r8 = v3138;

    // 0x140cf604f: or r8, r11
    r8 = v3155;

    // 0x140cf6059: mov r11, r9
    r11 = v3201;

    // 0x140cf605f: imul r11, r10
    r11 = v3205;

    // 0x140cf607b: sub rsi, r8
    rsi = t9;

    // 0x140cf6088: add r11, rsi
    r11 = t10;

    // 0x140cf608b: imul r11, r10
    r11 = v3249;

    // 0x140cf608f: add r8, rax
    r8 = t11;

    // 0x140cf6092: add r8, r11
    r8 = t12;

    // 0x140cf60dc: mov r8, r9
    r8 = v3201;

    // 0x140cf60e2: sub r8, r10
    r8 = v3345;

    // 0x140cf60f8: add rsi, r10
    rsi = v3379;

    // 0x140cf60ff: add rsi, r11
    rsi = v3387;

    // 0x140cf6140: add r8, r10
    r8 = v3453;

    // 0x140cf6178: sub rax, r9
    rax = t13;

    // 0x140cf617b: add rax, rdx
    rax = t14;

    // 0x140cf6188: add rdx, rax
    rdx = t15;

    // 0x140cf618b: lea rax, [rcx + 0x1c]
    rax = t16;

    // 0x140cf6199: and r8, rax
    r8 = t17;

    // 0x140cf61a0: shr rcx, 0x2a
    rcx = t18;

    // 0x140cf61a8: adc ecx, 0
    rcx = t19;

    // 0x140cf61ab: shl rcx, 0x2a
    rcx = t20;

    // 0x140cf61af: sub r8, r9
    r8 = t21;

    // 0x140cf61b2: add r8, rcx
    r8 = t22;

    // 0x140cf62a5: mov r11, qword ptr [rbp - 0x30]
    r11 = v3043;

    // 0x140cf62a9: mov rsi, r11
    rsi = v4004;

    // 0x140cf62ac: xor rsi, r8
    rsi = t23;

    // 0x140cf62af: imul rsi, r8
    rsi = t24;

    // 0x140cf62b3: mov rdx, rsi
    rdx = v4015;

    // 0x140cf62b6: shr rdx, 0x3c
    rdx = t25;

    // 0x140cf62c1: mov rbx, rsi
    rbx = v4015;

    // 0x140cf62c6: shr rbx, cl
    rbx = t26;

    // 0x140cf62c9: mov ecx, edx
    rcx = t27;

    // 0x140cf62cb: shr rbx, cl
    rbx = t28;

    // 0x140cf62ce: xor rbx, rsi
    rbx = t29;

    // 0x140cf62db: mov r10, r11
    r10 = v4004;

    // 0x140cf62de: mov rdi, r11
    rdi = v4004;

    // 0x140cf62e1: xor r10, rsi
    r10 = t30;

    // 0x140cf62e4: imul r10, rsi
    r10 = t31;

    // 0x140cf62e8: mov rdx, r10
    rdx = v4086;

    // 0x140cf62eb: shr rdx, 0x3c
    rdx = t32;

    // 0x140cf62ef: mov r15, r10
    r15 = v4086;

    // 0x140cf62f4: shr r15, cl
    r15 = t33;

    // 0x140cf62f7: mov ecx, edx
    rcx = t34;

    // 0x140cf62f9: shr r15, cl
    r15 = t35;

    // 0x140cf62fc: imul rbx, r8
    rbx = t36;

    // 0x140cf630a: mov r14, rdi
    r14 = v4077;

    // 0x140cf630d: xor r14, r11
    r14 = t37;

    // 0x140cf6310: imul r14, r11
    r14 = t38;

    // 0x140cf6314: mov rdx, r14
    rdx = v4135;

    // 0x140cf6317: shr rdx, 0x3c
    rdx = t39;

    // 0x140cf631b: mov r8, r14
    r8 = v4135;

    // 0x140cf6320: shr r8, cl
    r8 = t40;

    // 0x140cf6323: mov ecx, edx
    rcx = t41;

    // 0x140cf6325: shr r8, cl
    r8 = t42;

    // 0x140cf6328: xor r15, r10
    r15 = t43;

    // 0x140cf632b: imul r15, rsi
    r15 = t44;

    // 0x140cf632f: xor r8, r14
    r8 = t45;

    // 0x140cf6332: imul r8, r11
    r8 = t46;

    // 0x140cf6336: xor r8, rbx
    r8 = t47;

    // 0x140cf6343: mov r10, rdi
    r10 = v4077;

    // 0x140cf6346: xor r10, rsi
    r10 = t48;

    // 0x140cf6349: imul r10, rsi
    r10 = t49;

    // 0x140cf634d: mov rdx, r10
    rdx = v4209;

    // 0x140cf6350: shr rdx, 0x3c
    rdx = t50;

    // 0x140cf6354: mov r11, r10
    r11 = v4209;

    // 0x140cf6359: shr r11, cl
    r11 = t51;

    // 0x140cf635c: mov ecx, edx
    rcx = t52;

    // 0x140cf635e: shr r11, cl
    r11 = t53;

    // 0x140cf636b: xor rcx, r8
    rcx = t54;

    // 0x140cf636e: xor r11, r10
    r11 = t55;

    // 0x140cf6371: imul r11, rsi
    r11 = t56;

    // 0x140cf6375: xor r11, rbx
    r11 = t57;

    // 0x140cf6382: xor rdx, r11
    rdx = t58;

    // 0x140cf6385: xor r15, rbx
    r15 = t59;

    // 0x140cf6399: add rsi, r15
    rsi = t60;

    // 0x140cf639f: or rdx, rcx
    rdx = t61;

    // 0x140cf63a2: sete r8b
    r8 = t62;

    // 0x140cf63b0: mov r11, rdi
    r11 = v4077;

    // 0x140cf63b3: xor r11, r10
    r11 = t63;

    // 0x140cf63b6: imul r11, r10
    r11 = t64;

    // 0x140cf63ba: mov rdx, r11
    rdx = v4334;

    // 0x140cf63bd: shr rdx, 0x3c
    rdx = t65;

    // 0x140cf63c1: mov r14, r11
    r14 = v4334;

    // 0x140cf63c6: shr r14, cl
    r14 = t66;

    // 0x140cf63c9: mov ecx, edx
    rcx = t67;

    // 0x140cf63cb: shr r14, cl
    r14 = t68;

    // 0x140cf63ce: xor r14, r11
    r14 = t69;

    // 0x140cf63d1: imul r14, r10
    r14 = t70;

    // 0x140cf63d5: xor r14, rbx
    r14 = t71;

    // 0x140cf63ea: sete al
    rax = t72;

    // 0x140cf63ed: and eax, r8d
    rax = t73;

    // 0x140cf63f0: mov r12, rax
    r12 = v4401;

    // 0x140cf6404: mov r15, qword ptr [rbp - 0x88]
    r15 = v3279;

    // 0x140cf640b: mov r10, r15
    r10 = v4423;

    // 0x140cf640e: xor r10, r8
    r10 = v4421;

    // 0x140cf6415: mov rdx, r10
    rdx = v4434;

    // 0x140cf6423: mov rbx, r10
    rbx = v4434;

    // 0x140cf6428: shr rbx, cl
    rbx = v4464;

    // 0x140cf643d: mov r14, r15
    r14 = v4423;

    // 0x140cf6440: xor r14, r11
    r14 = v4491;

    // 0x140cf6447: mov rdx, r14
    rdx = v4502;

    // 0x140cf644e: mov r10, r14
    r10 = v4502;

    // 0x140cf6453: shr r10, cl
    r10 = v4515;

    // 0x140cf6473: mov r11, r15
    r11 = v4423;

    // 0x140cf6476: xor r11, r8
    r11 = v4557;

    // 0x140cf647d: mov rdx, r11
    rdx = v4568;

    // 0x140cf6484: mov r14, r11
    r14 = v4568;

    // 0x140cf6489: shr r14, cl
    r14 = v4581;

    // 0x140cf64b5: imul rsi, r12
    rsi = t74;

    // 0x140cf64c5: mov r12, r13
    r12 = v2859;

    // 0x140cf64c8: mov r13, qword ptr [rbp - 0x38]
    r13 = v2922;

    // 0x140cf64e0: sub r8, rsi
    r8 = t75;

    // 0x140cf64ff: mov rdi, r15
    rdi = v4423;

    // 0x140cf6502: mov r14, r15
    r14 = v4423;

    // 0x140cf6505: xor r14, r11
    r14 = v4712;

    // 0x140cf650c: mov rdx, r14
    rdx = v4725;

    // 0x140cf6513: mov r15, r14
    r15 = v4725;

    // 0x140cf6518: shr r15, cl
    r15 = v4738;

    // 0x140cf6527: mov rcx, r13
    rcx = v4658;

    // 0x140cf6551: mov r14, rdx
    r14 = v4811;

    // 0x140cf6562: mov r10, rdi
    r10 = v4714;

    // 0x140cf6565: xor r10, r9
    r10 = v4831;

    // 0x140cf656c: mov rdx, r10
    rdx = v4842;

    // 0x140cf6573: mov r11, r10
    r11 = v4842;

    // 0x140cf6578: shr r11, cl
    r11 = v4855;

    // 0x140cf658a: add r8, rsi
    r8 = v4637;

    // 0x140cf658d: sub r11, r8
    r11 = t76;

    // 0x140cf659a: add rax, r11
    rax = t77;

    // 0x140cf65a1: add rax, r8
    rax = v4893;

    // 0x140cf65a4: mov rdi, rax
    rdi = v4923;

    // 0x140cf65b5: mov r13, qword ptr [rbp - 0x20]
    r13 = v3123;

    // 0x140cf65b9: mov r9, r13
    r9 = v4946;

    // 0x140cf65c3: mov rdx, r9
    rdx = v4957;

    // 0x140cf65d5: mov r8, r9
    r8 = v4957;

    // 0x140cf65f3: mov r10, r13
    r10 = v4946;

    // 0x140cf65fd: mov rdx, r10
    rdx = v5040;

    // 0x140cf6604: mov rsi, r10
    rsi = v5040;

    // 0x140cf661b: mov r14, qword ptr [rbp - 0x90]
    r14 = v2903;

    // 0x140cf662f: sub r12, rdi
    r12 = t78;

    // 0x140cf6661: mov r9, r13
    r9 = v4946;

    // 0x140cf666b: mov rdx, r9
    rdx = v5168;

    // 0x140cf6672: mov r10, r9
    r10 = v5168;

    // 0x140cf66aa: mov r9, r13
    r9 = v4946;

    // 0x140cf66b4: mov rdx, r9
    rdx = v5258;

    // 0x140cf66bb: mov r10, r9
    r10 = v5258;

    // 0x140cf66f9: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3017;

    // 0x140cf66fd: mov r10, rdi
    r10 = v5348;

    // 0x140cf6707: mov rdx, r10
    rdx = v5359;

    // 0x140cf670e: mov r8, r10
    r8 = v5359;

    // 0x140cf6718: shr r8, cl
    r8 = v5376;

    // 0x140cf672c: mov r10, rdi
    r10 = v5348;

    // 0x140cf6736: mov rdx, r10
    rdx = v5414;

    // 0x140cf673d: mov r15, r10
    r15 = v5414;

    // 0x140cf677a: mov r11, rdi
    r11 = v5348;

    // 0x140cf6784: mov rdx, r11
    rdx = v5508;

    // 0x140cf678b: mov r15, r11
    r15 = v5508;

    // 0x140cf67c8: mov rdx, rdi
    rdx = v5584;

    // 0x140cf67cf: mov r11, rdi
    r11 = v5584;

    // 0x140cf680c: mov rcx, r13
    rcx = v4946;

    // 0x140cf6816: mov rdx, rcx
    rdx = v5678;

    // 0x140cf681d: mov r11, rcx
    r11 = v5678;

    // 0x140cf6820: mov r10, rcx
    r10 = v5678;

    // 0x140cf6837: mov r15, rcx
    r15 = v5717;

    // 0x140cf684f: mov rax, r11
    rax = v5748;

    // 0x140cf6852: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4923;

    // 0x140cf6856: sub rax, rdi
    rax = t79;

    // 0x140cf6859: mov r14, r12
    r14 = v5118;

    // 0x140cf6863: sub rax, r12
    rax = v5770;

    // 0x140cf6870: add r13, rax
    r13 = t80;

    // 0x140cf687d: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3030;

    // 0x140cf6881: mov r8, rbx
    r8 = v5811;

    // 0x140cf6884: xor r8, r9
    r8 = t81;

    // 0x140cf6887: imul r8, r9
    r8 = t82;

    // 0x140cf688b: mov rdx, r8
    rdx = v5822;

    // 0x140cf688e: shr rdx, 0x3c
    rdx = t83;

    // 0x140cf6892: mov r12, qword ptr [rbp - 0x40]
    r12 = v4656;

    // 0x140cf689d: mov rsi, r8
    rsi = v5822;

    // 0x140cf68a2: shr rsi, cl
    rsi = t84;

    // 0x140cf68a5: mov ecx, edx
    rcx = t85;

    // 0x140cf68a7: shr rsi, cl
    rsi = t86;

    // 0x140cf68aa: xor rsi, r8
    rsi = t87;

    // 0x140cf68b7: mov r11, rbx
    r11 = v5811;

    // 0x140cf68ba: xor r11, r10
    r11 = t88;

    // 0x140cf68bd: imul r11, r10
    r11 = t89;

    // 0x140cf68c1: mov rdx, r11
    rdx = v5893;

    // 0x140cf68c4: shr rdx, 0x3c
    rdx = t90;

    // 0x140cf68c8: mov r8, r11
    r8 = v5893;

    // 0x140cf68cd: shr r8, cl
    r8 = t91;

    // 0x140cf68d0: mov ecx, edx
    rcx = t92;

    // 0x140cf68d2: shr r8, cl
    r8 = t93;

    // 0x140cf68d5: imul rsi, r9
    rsi = t94;

    // 0x140cf68d9: xor r8, r11
    r8 = t95;

    // 0x140cf68dc: imul r8, r10
    r8 = t96;

    // 0x140cf68ee: mov r15, qword ptr [rbp - 0x98]
    r15 = v3503;

    // 0x140cf68f8: add r13, r14
    r13 = v5778;

    // 0x140cf68fb: add r13, rdi
    r13 = v5768;

    // 0x140cf6908: sub r9, r13
    r9 = t97;

    // 0x140cf6916: xor rsi, r8
    rsi = t98;

    // 0x140cf6928: sete dil
    rdi = t99;

    // 0x140cf6939: mov r10, rbx
    r10 = v5811;

    // 0x140cf693c: xor r10, rsi
    r10 = t100;

    // 0x140cf693f: imul r10, rsi
    r10 = t101;

    // 0x140cf6943: mov rdx, r10
    rdx = v6055;

    // 0x140cf6946: shr rdx, 0x3c
    rdx = t102;

    // 0x140cf694a: mov r11, r10
    r11 = v6055;

    // 0x140cf694f: shr r11, cl
    r11 = t103;

    // 0x140cf6952: mov ecx, edx
    rcx = t104;

    // 0x140cf6954: shr r11, cl
    r11 = t105;

    // 0x140cf6957: xor r11, r10
    r11 = t106;

    // 0x140cf695a: imul r11, rsi
    r11 = t107;

    // 0x140cf695e: xor r11, r8
    r11 = t108;

    // 0x140cf6970: sete dl
    rdx = t109;

    // 0x140cf6973: mov r14d, edx
    r14 = t110;

    // 0x140cf6983: mov r10, rbx
    r10 = v5811;

    // 0x140cf6986: xor r10, rsi
    r10 = t111;

    // 0x140cf6989: imul r10, rsi
    r10 = t112;

    // 0x140cf698d: mov rdx, r10
    rdx = v6147;

    // 0x140cf6990: shr rdx, 0x3c
    rdx = t113;

    // 0x140cf6994: mov r12, r10
    r12 = v6147;

    // 0x140cf6999: shr r12, cl
    r12 = t114;

    // 0x140cf699c: mov ecx, edx
    rcx = t115;

    // 0x140cf699e: shr r12, cl
    r12 = t116;

    // 0x140cf69a1: xor r12, r10
    r12 = t117;

    // 0x140cf69a4: imul r12, rsi
    r12 = t118;

    // 0x140cf69a8: mov r11d, edi
    r11 = t119;

    // 0x140cf69ab: and r11b, r14b
    r11 = t120;

    // 0x140cf69ae: and r11b, r15b
    r11 = t121;

    // 0x140cf69b1: xor r12, r8
    r12 = t122;

    // 0x140cf69c3: sete dl
    rdx = t123;

    // 0x140cf69c6: mov edi, edx
    rdi = t124;

    // 0x140cf69d5: xor rbx, r10
    rbx = t125;

    // 0x140cf69d8: imul rbx, r10
    rbx = t126;

    // 0x140cf69dc: mov rdx, rbx
    rdx = v6254;

    // 0x140cf69df: shr rdx, 0x3c
    rdx = t127;

    // 0x140cf69e3: mov rsi, rbx
    rsi = v6254;

    // 0x140cf69e8: shr rsi, cl
    rsi = t128;

    // 0x140cf69eb: mov ecx, edx
    rcx = t129;

    // 0x140cf69ed: shr rsi, cl
    rsi = t130;

    // 0x140cf69f0: mov rax, qword ptr [rbp - 0x48]
    rax = v3615;

    // 0x140cf6a01: xor rsi, rbx
    rsi = t131;

    // 0x140cf6a04: imul rsi, r10
    rsi = t132;

    // 0x140cf6a08: xor rsi, r8
    rsi = t133;

    // 0x140cf6a0f: mov rax, rsi
    rax = v6312;

    // 0x140cf6a12: sub rax, qword ptr [rbp - 0x10]
    rax = t134;

    // 0x140cf6a16: sub rax, qword ptr [rbp - 0xc0]
    rax = v6332;

    // 0x140cf6a1d: sub rax, qword ptr [rbp - 0xc8]
    rax = v6340;

    // 0x140cf6a24: sub rax, r9
    rax = v6348;

    // 0x140cf6a31: add rcx, rax
    rcx = t135;

    // 0x140cf6a34: add r13, qword ptr [rbp - 0x60]
    r13 = t136;

    // 0x140cf6a38: add r13, r9
    r13 = v6374;

    // 0x140cf6a45: add rax, r13
    rax = t137;

    // 0x140cf6a52: mov r10, rdx
    r10 = v6402;

    // 0x140cf6a59: add rax, rcx
    rax = v6392;

    // 0x140cf6a5c: mov rbx, rax
    rbx = v6426;

    // 0x140cf6a63: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3279;

    // 0x140cf6a6a: mov rcx, rsi
    rcx = v6447;

    // 0x140cf6a6d: mov r9, qword ptr [rbp - 0x30]
    r9 = v3043;

    // 0x140cf6a71: sub rcx, r9
    rcx = t138;

    // 0x140cf6a74: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4811;

    // 0x140cf6a78: mov r12, qword ptr [rbp - 0xd0]
    r12 = v4660;

    // 0x140cf6a7f: or rdi, r12
    rdi = v6463;

    // 0x140cf6a86: add rcx, r9
    rcx = v6451;

    // 0x140cf6a93: mov r11, qword ptr [rbp - 0x58]
    r11 = v2844;

    // 0x140cf6a97: imul r8, r11
    r8 = t139;

    // 0x140cf6a9b: sub r11, rcx
    r11 = t140;

    // 0x140cf6a9e: mov rax, qword ptr [rbp - 0x80]
    rax = v5105;

    // 0x140cf6aa6: sub r8, rcx
    r8 = t141;

    // 0x140cf6aa9: sub r8, rax
    r8 = v6506;

    // 0x140cf6aac: sub r11, rax
    r11 = v6492;

    // 0x140cf6aaf: add rax, rcx
    rax = v6476;

    // 0x140cf6ab2: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5717;

    // 0x140cf6aba: sub r11, r8
    r11 = v6522;

    // 0x140cf6abd: add rax, r8
    rax = v6530;

    // 0x140cf6ac0: or r10, qword ptr [rbp - 0x18]
    r10 = v5994;

    // 0x140cf6ac8: add rax, r11
    rax = v6552;

    // 0x140cf6acb: sub r9, rsi
    r9 = v6451;

    // 0x140cf6ace: mov r14b, byte ptr [rbp - 1]
    r14 = t142;

    // 0x140cf6ad2: mov r11d, r14d
    r11 = t143;

    // 0x140cf6ad9: or r11b, r8b
    r11 = t144;

    // 0x140cf6adc: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4787;

    // 0x140cf6aea: mov r13, qword ptr [rbp - 0xa0]
    r13 = v2673;

    // 0x140cf6af9: setne bl
    rbx = t145;

    // 0x140cf6b06: imul r15, qword ptr [rbp - 0xa8]
    r15 = t146;

    // 0x140cf6b18: add rax, r15
    rax = t147;

    // 0x140cf6b23: sub r15, rax
    r15 = v6638;

    // 0x140cf6b30: add rax, r15
    rax = t148;

    // 0x140cf6b3c: or bl, r8b
    rbx = t145;

    // 0x140cf6b3f: and bl, r11b
    rbx = t145;

    // 0x140cf6b42: sub r15, rax
    r15 = v6667;

    // 0x140cf6b4f: add rax, r15
    rax = t149;

    // 0x140cf6b52: mov r8, qword ptr [rbp - 0x80]
    r8 = v5105;

    // 0x140cf6b5e: or r8, rdx
    r8 = v6538;

    // 0x140cf6b61: or r10, r8
    r10 = v6749;

    // 0x140cf6b67: or r10, rbx
    r10 = v6763;

    // 0x140cf6b6a: mov rax, r9
    rax = v6579;

    // 0x140cf6b6d: imul rax, r10
    rax = v6772;

    // 0x140cf6b71: add rax, rsi
    rax = v6774;

    // 0x140cf6b7b: mov eax, r14d
    rax = t150;

    // 0x140cf6b7e: or al, byte ptr [rbp - 6]
    rax = t151;

    // 0x140cf6b8b: mov r12, qword ptr [rbp - 0x100]
    r12 = v3071;

    // 0x140cf6ba4: mov r9, qword ptr [rbp - 0x108]
    r9 = v3110;

    // 0x140cf6bb4: or rax, rdx
    rax = v6833;

    // 0x140cf6bb7: imul rax, r12
    rax = v6823;

    // 0x140cf6bbe: sub rbx, rax
    rbx = v6811;

    // 0x140cf6bc1: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5994;

    // 0x140cf6bc9: sub r14, rax
    r14 = v6817;

    // 0x140cf6bcc: sub r14, rbx
    r14 = v6873;

    // 0x140cf6bcf: add rbx, rax
    rbx = v6851;

    // 0x140cf6bd2: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6402;

    // 0x140cf6bda: add rbx, r14
    rbx = v6899;

    // 0x140cf6be4: mov rax, qword ptr [rbp - 0x118]
    rax = v3084;

    // 0x140cf6beb: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3217;

    // 0x140cf6bf2: sub r9, rax
    r9 = t152;

    // 0x140cf6bf9: add r9, rax
    r9 = v6922;

    // 0x140cf6bfc: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3138;

    // 0x140cf6c03: sub rax, rdi
    rax = v6922;

    // 0x140cf6c06: imul rax, r10
    rax = v6948;

    // 0x140cf6c0a: add rax, rdi
    rax = v6956;

    // 0x140cf6c1e: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3097;

    // 0x140cf6c25: imul rax, rdi
    rax = t153;

    // 0x140cf6c29: sub rdi, r9
    rdi = t154;

    // 0x140cf6c30: sub rax, r9
    rax = t155;

    // 0x140cf6c33: add r9, r8
    r9 = v6938;

    // 0x140cf6c36: sub rax, r8
    rax = v6999;

    // 0x140cf6c39: sub rdi, r8
    rdi = v6987;

    // 0x140cf6c40: add r9, rax
    r9 = v7007;

    // 0x140cf6c43: sub rdi, rax
    rdi = v7023;

    // 0x140cf6c4a: add rdi, r9
    rdi = v7035;

    // 0x140cf6c5e: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2831;

    // 0x140cf6c65: add r8, qword ptr [rbp - 0xf0]
    r8 = t156;

    // 0x140cf6c6c: mov rax, qword ptr [rbp - 0xb0]
    rax = v3058;

    // 0x140cf6c83: mov r10, qword ptr [rbp - 0x40]
    r10 = v4656;

    // 0x140cf6c8a: mov r9, qword ptr [rbp - 0x90]
    r9 = v2903;

    // 0x140cf6cbb: sub ebx, r8d
    rbx = t157;

    // 0x140cf6cc1: add ebx, r8d
    rbx = t158;

    // 0x140cf6cd1: sub r14d, ebx
    r14 = t159;

    // 0x140cf6cd8: add r14d, ebx
    r14 = t158;

    // 0x140cf6cea: sub ebx, r14d
    rbx = t160;

    // 0x140cf6ced: mov r9, qword ptr [rbp - 0x98]
    r9 = v3503;

    // 0x140cf6cff: add ebx, r14d
    rbx = t158;

    // 0x140cf6d02: mov r10d, dword ptr [rbp - 0x68]
    r10 = t161;

    // 0x140cf6d06: mov r14d, r10d
    r14 = t161;

    // 0x140cf6d09: mov eax, dword ptr [rbp - 0x6c]
    rax = t162;

    // 0x140cf6d0c: and r14d, eax
    r14 = t163;

    // 0x140cf6d0f: mov edx, dword ptr [rbp - 0x64]
    rdx = t164;

    // 0x140cf6d12: and al, dl
    rax = t165;

    // 0x140cf6d14: and al, r9b
    rax = t166;

    // 0x140cf6d23: sub r9d, ebx
    r9 = t167;

    // 0x140cf6d2a: add r9d, ebx
    r9 = t158;

    // 0x140cf6d2d: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v2673;

    // 0x140cf6d3c: shr r8, 0x10
    r8 = t168;

    // 0x140cf6d44: sub rdi, r8
    rdi = t169;

    // 0x140cf6d4b: add rdi, r8
    rdi = v7367;

    // 0x140cf6d66: sub r9, rdi
    r9 = t170;

    // 0x140cf6d6d: add r9, rdi
    r9 = v7393;

    // 0x140cf6d74: sub rcx, r9
    rcx = t171;

    // 0x140cf6d82: lea r8, [r9 + rcx]
    r8 = v7438;

    // 0x140cf6d86: neg r9
    r9 = t172;

    // 0x140cf6d89: sub r9, rcx
    r9 = v7476;

    // 0x140cf6d96: add rax, r9
    rax = t173;

    // 0x140cf6d9d: add rax, r8
    rax = v7474;

    // 0x140cf6da0: mov r12, rbx
    r12 = v7360;

    // 0x140cf6da9: shr rax, 0x20
    rax = t174;

    // 0x140cf6dbe: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2831;

    // 0x140cf6dc5: add rax, qword ptr [rbp - 0x50]
    rax = t175;

    // 0x140cf6dc9: lea esi, [rax - 0x4e75]
    rsi = t176;

    // 0x140cf6de0: shr rax, 0x10
    rax = t177;

    // 0x140cf6dee: add rsi, rax
    rsi = t178;

    // 0x140cf6dff: add rax, rsi
    rax = v7596;

    // 0x140cf6e41: imul rsi, qword ptr [rbp - 0xa8]
    rsi = t179;

    // 0x140cf6e49: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6734;

    // 0x140cf6e4d: sub r15, rcx
    r15 = v6714;

    // 0x140cf6e5a: add rax, r15
    rax = t180;

    // 0x140cf6e62: sub r15, rax
    r15 = v7667;

    // 0x140cf6e6f: add rdi, r15
    rdi = t181;

    // 0x140cf6e77: sub r15, rdi
    r15 = v7689;

    // 0x140cf6e84: add r8, r15
    r8 = t182;

    // 0x140cf6e8c: add rsi, qword ptr [rbp - 0xb0]
    rsi = t183;

    // 0x140cf6e93: add rsi, qword ptr [rbp - 0x30]
    rsi = v7733;

    // 0x140cf6e97: add rsi, qword ptr [rbp - 0x28]
    rsi = v7741;

    // 0x140cf6e9b: add rsi, rcx
    rsi = v7749;

    // 0x140cf6e9e: add rsi, rax
    rsi = v7757;

    // 0x140cf6ea1: add rsi, rdi
    rsi = v7765;

    // 0x140cf6ea4: add rsi, r8
    rsi = v7773;

    // 0x140cf6eb1: add rax, rsi
    rax = t184;

    // 0x140cf6eb4: add rax, qword ptr [rbp - 0x48]
    rax = t185;

    // 0x140cf6ebf: pop rbp
    rbp = v2057;

    // 0x14048d62e: mov rsp, r12
    rsp = v7514;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6571;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6778;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6903;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6960;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7055;

    // 0x1401b0de6: mov rsi, rcx
    rsi = v7833;

    // 0x1401b0df3: mov r8, rcx
    r8 = v7833;

    // 0x1401b0df6: imul r8, rax
    r8 = t186;

    // 0x1401b0dfa: mov r14, r8
    r14 = v7985;

    // 0x1401b0dfd: shr r14, 0x20
    r14 = t187;

    // 0x1401b0e01: mov rcx, r8
    rcx = v7985;

    // 0x1401b0e04: shr rcx, 0x3c
    rcx = t188;

    // 0x1401b0e08: mov r15, r14
    r15 = v7991;

    // 0x1401b0e0b: shr r15, cl
    r15 = t189;

    // 0x1401b0fb1: pop rbx
    rbx = v7883;

    // 0x1401b0fb2: pop rdi
    rdi = v7885;

    // 0x1401b0fb3: pop rsi
    rsi = v7853;

    // 0x1401b0fb4: pop r14
    r14 = v7845;

    // 0x1401b0fb6: pop r15
    r15 = v7869;

    // 0x14038d0ae: pop rax
    rax = v7981;

    // 0x14038d0c9: pop rax
    rax = v8271;

    // 0x14038d18b: pop rbx
    rbx = v8033;

    // 0x14038d18c: pop rax
    rax = v8318;

    // 0x14216163f: mov rax, qword ptr [r12]
    rax = v8667;

    // 0x14169c33c: mov rbp, rsp
    rbp = v8799;

    // 0x14169c346: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v8396;

    // 0x14169c34e: mov r9, qword ptr [r12 + 0x1b0]
    r9 = v8760;

    // 0x14169c382: mov rax, qword ptr [r12 + 0x120]
    rax = v7875;

    // 0x14169c3a2: mov rcx, r10
    rcx = v8907;

    // 0x14169c3a5: sub rcx, rax
    rcx = t190;

    // 0x14169c3ac: mov rax, rcx
    rax = v8911;

    // 0x14169c3af: sub rax, rdi
    rax = t191;

    // 0x14169c3bc: add r11, rax
    r11 = t192;

    // 0x14169c3c9: mov r8, rsi
    r8 = v8821;

    // 0x14169c3d3: mov rdx, r8
    rdx = v8961;

    // 0x14169c3e4: mov rax, r9
    rax = v8823;

    // 0x14169c3ed: mov rbx, r8
    rbx = v8961;

    // 0x14169c408: mov r13, rsi
    r13 = v8821;

    // 0x14169c412: mov rdx, r13
    rdx = v9042;

    // 0x14169c419: mov r8, r13
    r8 = v9042;

    // 0x14169c43f: mov r15, rsi
    r15 = v8821;

    // 0x14169c450: mov rdx, r15
    rdx = v9119;

    // 0x14169c457: mov r13, r15
    r13 = v9119;

    // 0x14169c49b: mov r15, rsi
    r15 = v8821;

    // 0x14169c4a5: mov rdx, r15
    rdx = v9215;

    // 0x14169c4ac: mov r13, r15
    r13 = v9215;

    // 0x14169c4e2: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8885;

    // 0x14169c4e6: sub rcx, r14
    rcx = t193;

    // 0x14169c4e9: add rdi, rcx
    rdi = t194;

    // 0x14169c4f6: add rdx, rdi
    rdx = t195;

    // 0x14169c4fd: add rdx, r11
    rdx = v9314;

    // 0x14169c500: mov r8, qword ptr [rbp - 8]
    r8 = v8872;

    // 0x14169c504: imul rdx, r8
    rdx = v9326;

    // 0x14169c529: mov r15, rax
    r15 = v8987;

    // 0x14169c52c: add rdi, rcx
    rdi = t196;

    // 0x14169c52f: sub rdi, rdx
    rdi = t197;

    // 0x14169c53c: add rbx, rdi
    rbx = t198;

    // 0x14169c53f: add rdx, r14
    rdx = t199;

    // 0x14169c542: imul rbx, r11
    rbx = v9388;

    // 0x14169c546: mov rdi, r11
    rdi = v9357;

    // 0x14169c549: mov rax, qword ptr [rbp - 0xc0]
    rax = v8663;

    // 0x14169c550: mov rsi, qword ptr [rax]
    rsi = v8700;

    // 0x14169c55a: mov rsi, qword ptr [rax + 8]
    rsi = v8000;

    // 0x14169c562: mov rsi, qword ptr [rax + 0x30]
    rsi = v7985;

    // 0x14169c56a: mov rsi, qword ptr [rax + 0x48]
    rsi = v7843;

    // 0x14169c572: mov rsi, qword ptr [rax + 0xa8]
    rsi = v8305;

    // 0x14169c57d: mov rsi, qword ptr [rax + 0xc0]
    rsi = v8380;

    // 0x14169c58b: mov rsi, qword ptr [rax + 0xe8]
    rsi = v7863;

    // 0x14169c599: mov rsi, qword ptr [rax + 0x108]
    rsi = v7871;

    // 0x14169c5a7: mov rsi, qword ptr [rax + 0x128]
    rsi = v7877;

    // 0x14169c5b5: mov rsi, qword ptr [rax + 0x170]
    rsi = v7889;

    // 0x14169c5c3: mov rsi, qword ptr [rax + 0x198]
    rsi = v8719;

    // 0x14169c5d1: mov rsi, qword ptr [rax + 0x1a0]
    rsi = v8732;

    // 0x14169c5df: mov rax, qword ptr [rax + 0x1a8]
    rax = v8745;

    // 0x14169c5f8: mov rdx, rax
    rdx = v9581;

    // 0x14169c5fe: mov rbx, r10
    rbx = v8907;

    // 0x14169c601: sub rbx, rax
    rbx = v9604;

    // 0x14169c608: add rbx, rdx
    rbx = v9596;

    // 0x14169c618: mov r11, r15
    r11 = v9368;

    // 0x14169c61b: add rdx, rcx
    rdx = t200;

    // 0x14169c61e: imul rbx, r8
    rbx = v9618;

    // 0x14169c622: sub rdx, rbx
    rdx = t201;

    // 0x14169c62f: add rcx, rdx
    rcx = t202;

    // 0x14169c639: imul rcx, rdi
    rcx = v9659;

    // 0x14169c659: mov rcx, rax
    rcx = v9690;

    // 0x14169c66b: or rcx, rdx
    rcx = v9707;

    // 0x14169c675: mov rdx, r14
    rdx = v9292;

    // 0x14169c67b: add rcx, r10
    rcx = v9746;

    // 0x14169c67e: sub rdx, r10
    rdx = v9767;

    // 0x14169c681: mov rax, qword ptr [rbp - 0x50]
    rax = v8842;

    // 0x14169c685: or rax, rdi
    rax = v9408;

    // 0x14169c68c: imul rdx, rax
    rdx = v9783;

    // 0x14169c69d: mov r15, rsi
    r15 = v9815;

    // 0x14169c6a0: xor r15, r14
    r15 = v9817;

    // 0x14169c6a7: mov rdx, r15
    rdx = v9828;

    // 0x14169c6ae: mov rbx, r15
    rbx = v9828;

    // 0x14169c6cd: mov r13, rsi
    r13 = v9815;

    // 0x14169c6d0: xor r13, r14
    r13 = v9872;

    // 0x14169c6d7: mov rdx, r13
    rdx = v9883;

    // 0x14169c6de: mov r15, r13
    r15 = v9883;

    // 0x14169c70d: mov rdx, rsi
    rdx = v9815;

    // 0x14169c717: xor rdx, r14
    rdx = v9943;

    // 0x14169c71e: mov rax, rdx
    rax = v9965;

    // 0x14169c725: mov r15, rdx
    r15 = v9965;

    // 0x14169c768: mov r8, qword ptr [rbp - 0x10]
    r8 = v8911;

    // 0x14169c76c: add r8, r14
    r8 = t203;

    // 0x14169c783: xor rsi, r10
    rsi = v10074;

    // 0x14169c78a: mov rax, rsi
    rax = v10083;

    // 0x14169c791: mov r13, rsi
    r13 = v10083;

    // 0x14169c7d6: mov rax, qword ptr [rbp - 0x70]
    rax = v8885;

    // 0x14169c7da: sub r14, rax
    r14 = t204;

    // 0x14169c7dd: sub r14, r8
    r14 = v10189;

    // 0x14169c7e0: imul r14, qword ptr [rbp - 0x38]
    r14 = v10197;

    // 0x14169c7e5: add rdi, rax
    rdi = t205;

    // 0x14169c7e8: add rdi, r8
    rdi = v10209;

    // 0x14169c7eb: add rdi, r14
    rdi = t206;

    // 0x14169c7ff: mov rsi, qword ptr [rbp - 0x40]
    rsi = v9464;

    // 0x14169c816: mov rbx, rax
    rbx = v10273;

    // 0x14169c826: mov rdi, r11
    rdi = v9635;

    // 0x14169c84e: mov r11, qword ptr [rbp - 0x28]
    r11 = v9451;

    // 0x14169c852: mov r9, r11
    r9 = v10325;

    // 0x14169c85c: mov rsi, r9
    rsi = v10336;

    // 0x14169c865: mov r13, rdi
    r13 = v10292;

    // 0x14169c86f: mov r8, r9
    r8 = v10336;

    // 0x14169c87c: xor r8, r9
    r8 = v10336;

    // 0x14169c88d: mov rax, r11
    rax = v10325;

    // 0x14169c897: mov rsi, rax
    rsi = v10413;

    // 0x14169c89e: mov rdi, rax
    rdi = v10413;

    // 0x14169c8b8: mov r9, r11
    r9 = v10325;

    // 0x14169c8bb: mov r14, r11
    r14 = v10325;

    // 0x14169c8c5: mov rsi, r9
    rsi = v10466;

    // 0x14169c8cc: mov r11, r9
    r11 = v10466;

    // 0x14169c8f1: mov r9, r14
    r9 = v10457;

    // 0x14169c8fb: mov rsi, r9
    rsi = v10532;

    // 0x14169c902: mov r10, r9
    r10 = v10532;

    // 0x14169c933: imul rbx, qword ptr [rbp - 0x18]
    rbx = v10281;

    // 0x14169c968: mov r9, r14
    r9 = v10457;

    // 0x14169c972: mov rsi, r9
    rsi = v10671;

    // 0x14169c979: mov r10, r9
    r10 = v10671;

    // 0x14169c9a7: mov r14, rax
    r14 = v10736;

    // 0x14169c9b8: mov rdi, qword ptr [rbp - 0x98]
    rdi = v9568;

    // 0x14169c9bf: mov rax, rdi
    rax = v10758;

    // 0x14169c9c9: mov rsi, rax
    rsi = v10769;

    // 0x14169c9d0: mov r8, rax
    r8 = v10769;

    // 0x14169c9ea: mov r9, rdi
    r9 = v10758;

    // 0x14169c9f4: mov rsi, r9
    rsi = v10820;

    // 0x14169c9fb: mov r10, r9
    r10 = v10820;

    // 0x14169ca3d: mov r8, rdi
    r8 = v10758;

    // 0x14169ca47: mov rsi, r8
    rsi = v10919;

    // 0x14169ca4e: mov r9, r8
    r9 = v10919;

    // 0x14169ca90: mov r8, rdi
    r8 = v10758;

    // 0x14169ca9a: mov rsi, r8
    rsi = v11026;

    // 0x14169caa1: mov r9, r8
    r9 = v11026;

    // 0x14169caae: xor r9, r8
    r9 = v11026;

    // 0x14169cadb: mov r8, rax
    r8 = v11111;

    // 0x14169caec: mov r9, rdi
    r9 = v10758;

    // 0x14169caf6: mov rsi, r9
    rsi = v11142;

    // 0x14169cafd: mov rdi, r9
    rdi = v11142;

    // 0x14169cb18: mov rax, rdi
    rax = v11186;

    // 0x14169cb1b: sub rax, r11
    rax = v11204;

    // 0x14169cb2f: add rdi, r11
    rdi = v10868;

    // 0x14169cb40: imul r14, qword ptr [rbp - 0x48]
    r14 = t207;

    // 0x14169cb4f: mov r9, r14
    r9 = v11240;

    // 0x14169cb52: xor r9, rax
    r9 = t208;

    // 0x14169cb55: imul r9, rax
    r9 = t209;

    // 0x14169cb59: mov rdx, r9
    rdx = v11255;

    // 0x14169cb5c: shr rdx, 0x3c
    rdx = t210;

    // 0x14169cb60: mov r15, r9
    r15 = v11255;

    // 0x14169cb6a: shr r15, cl
    r15 = t211;

    // 0x14169cb6d: mov ecx, edx
    rcx = t212;

    // 0x14169cb6f: shr r15, cl
    r15 = t213;

    // 0x14169cb72: xor r15, r9
    r15 = t214;

    // 0x14169cb75: imul r15, rax
    r15 = t215;

    // 0x14169cb83: mov r9, r14
    r9 = v11240;

    // 0x14169cb86: xor r9, rax
    r9 = t216;

    // 0x14169cb89: imul r9, rax
    r9 = t217;

    // 0x14169cb8d: mov rdx, r9
    rdx = v11313;

    // 0x14169cb90: shr rdx, 0x3c
    rdx = t218;

    // 0x14169cb94: mov r11, r9
    r11 = v11313;

    // 0x14169cb9a: shr r11, cl
    r11 = t219;

    // 0x14169cb9d: mov ecx, edx
    rcx = t220;

    // 0x14169cb9f: shr r11, cl
    r11 = t221;

    // 0x14169cba2: xor r11, r9
    r11 = t222;

    // 0x14169cba5: imul r11, rax
    r11 = t223;

    // 0x14169cba9: xor r15, r11
    r15 = t224;

    // 0x14169cbb6: xor rbx, r15
    rbx = t225;

    // 0x14169cbc3: mov r9, r14
    r9 = v11240;

    // 0x14169cbc6: xor r9, rax
    r9 = t226;

    // 0x14169cbc9: imul r9, rax
    r9 = t227;

    // 0x14169cbcd: mov rdx, r9
    rdx = v11385;

    // 0x14169cbd0: shr rdx, 0x3c
    rdx = t228;

    // 0x14169cbd4: mov r15, r9
    r15 = v11385;

    // 0x14169cbda: shr r15, cl
    r15 = t229;

    // 0x14169cbdd: mov ecx, edx
    rcx = t230;

    // 0x14169cbdf: shr r15, cl
    r15 = t231;

    // 0x14169cbe2: xor r15, r9
    r15 = t232;

    // 0x14169cbe5: imul r15, rax
    r15 = t233;

    // 0x14169cbe9: xor r15, r11
    r15 = t234;

    // 0x14169cbf6: xor rax, r15
    rax = t235;

    // 0x14169cbfc: mov r8, qword ptr [rbp - 8]
    r8 = v8872;

    // 0x14169cc14: sub r12, rdi
    r12 = v11468;

    // 0x14169cc17: imul r12, rcx
    r12 = v11470;

    // 0x14169cc1b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10155;

    // 0x14169cc26: lea r13, [rdi + r12]
    r13 = v11478;

    // 0x14169cc51: or rax, rbx
    rax = t236;

    // 0x14169cc54: sete al
    rax = t237;

    // 0x14169cc61: mov rbx, r14
    rbx = v11240;

    // 0x14169cc64: xor rbx, r9
    rbx = t238;

    // 0x14169cc67: imul rbx, r9
    rbx = t239;

    // 0x14169cc6b: mov rdx, rbx
    rdx = v11582;

    // 0x14169cc6e: shr rdx, 0x3c
    rdx = t240;

    // 0x14169cc72: mov r15, rbx
    r15 = v11582;

    // 0x14169cc78: shr r15, cl
    r15 = t241;

    // 0x14169cc7b: mov ecx, edx
    rcx = t242;

    // 0x14169cc7d: shr r15, cl
    r15 = t243;

    // 0x14169cc80: xor r15, rbx
    r15 = t244;

    // 0x14169cc83: imul r15, r9
    r15 = t245;

    // 0x14169cc87: and r8b, al
    r8 = t246;

    // 0x14169cc8a: xor r15, r11
    r15 = t247;

    // 0x14169cc9c: sete cl
    rcx = t248;

    // 0x14169cc9f: mov rsi, rcx
    rsi = v11658;

    // 0x14169cca2: movzx eax, r8b
    rax = t249;

    // 0x14169ccb0: xor r14, rbx
    r14 = t250;

    // 0x14169ccb3: imul r14, rbx
    r14 = t251;

    // 0x14169ccb7: mov rdx, r14
    rdx = v11675;

    // 0x14169ccba: shr rdx, 0x3c
    rdx = t252;

    // 0x14169ccbe: mov r8, r14
    r8 = v11675;

    // 0x14169ccc4: shr r8, cl
    r8 = t253;

    // 0x14169ccc7: mov ecx, edx
    rcx = t254;

    // 0x14169ccc9: shr r8, cl
    r8 = t255;

    // 0x14169cccc: and esi, eax
    rsi = t256;

    // 0x14169ccd2: xor r8, r14
    r8 = t257;

    // 0x14169ccd5: imul r8, rbx
    r8 = t258;

    // 0x14169ccd9: xor r8, r11
    r8 = t259;

    // 0x14169cce3: mov rax, r8
    rax = v11739;

    // 0x14169cce6: sub rax, rdi
    rax = v11757;

    // 0x14169cce9: sub rax, r12
    rax = t260;

    // 0x14169ccec: mov rdi, qword ptr [rbp - 0x30]
    rdi = v11547;

    // 0x14169ccf0: sub rax, rdi
    rax = v11767;

    // 0x14169ccfd: add r9, rax
    r9 = t261;

    // 0x14169cd0a: mov r10, qword ptr [rbp - 0x28]
    r10 = v9451;

    // 0x14169cd0e: mov r14, r10
    r14 = v11797;

    // 0x14169cd18: mov rdx, r14
    rdx = v11808;

    // 0x14169cd1f: mov r8, qword ptr [rbp - 0x80]
    r8 = v10292;

    // 0x14169cd2a: mov rbx, r14
    rbx = v11808;

    // 0x14169cd37: imul r9, rsi
    r9 = t262;

    // 0x14169cd42: lea rcx, [rdi + r9]
    rcx = v11860;

    // 0x14169cd4d: add rcx, r13
    rcx = t263;

    // 0x14169cd5a: sub rdi, rcx
    rdi = t264;

    // 0x14169cd67: mov rdx, r10
    rdx = v11797;

    // 0x14169cd71: mov r12, rdx
    r12 = v11917;

    // 0x14169cd78: mov r15, rdx
    r15 = v11917;

    // 0x14169cda1: mov r11, r10
    r11 = v11797;

    // 0x14169cdab: mov rdx, r11
    rdx = v11990;

    // 0x14169cdb2: mov r14, r11
    r14 = v11990;

    // 0x14169cde3: mov r9, qword ptr [rbp - 0x18]
    r9 = v9408;

    // 0x14169cdf5: imul rdi, rsi
    rdi = v11898;

    // 0x14169ce0a: mov r14, r10
    r14 = v11797;

    // 0x14169ce14: mov rdx, r14
    rdx = v12107;

    // 0x14169ce1b: mov r15, r14
    r15 = v12107;

    // 0x14169ce25: shr r15, cl
    r15 = v12124;

    // 0x14169ce4f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v10225;

    // 0x14169ce68: mov rcx, r10
    rcx = v11797;

    // 0x14169ce72: mov rdx, rcx
    rdx = v12212;

    // 0x14169ce79: mov r14, rcx
    r14 = v12212;

    // 0x14169ce7c: mov r8, rcx
    r8 = v12212;

    // 0x14169ce9a: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v9412;

    // 0x14169cea1: mov r13, rcx
    r13 = v12274;

    // 0x14169cec5: sub r13, rax
    r13 = v12278;

    // 0x14169ced6: sub r14, qword ptr [rbp - 0x58]
    r14 = v12267;

    // 0x14169cee1: sub r14, qword ptr [rbp - 0x30]
    r14 = v12371;

    // 0x14169cee5: sub r14, qword ptr [rbp - 0xd8]
    r14 = t265;

    // 0x14169ceec: sub r14, rdi
    r14 = t266;

    // 0x14169cef9: add rax, r14
    rax = t267;

    // 0x14169cefc: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v11502;

    // 0x14169cf06: add rdx, qword ptr [rbp - 0xe0]
    rdx = t268;

    // 0x14169cf0d: add rdx, rdi
    rdx = t269;

    // 0x14169cf1a: add rcx, rdx
    rcx = t270;

    // 0x14169cf21: add rcx, rax
    rcx = v12441;

    // 0x14169cf32: mov rax, qword ptr [rbp - 0x80]
    rax = v10292;

    // 0x14169cf45: or rax, qword ptr [rbp - 0x50]
    rax = v8842;

    // 0x14169cf57: mov rcx, qword ptr [rbp - 0x78]
    rcx = v9425;

    // 0x14169cf5b: imul rdi, rcx
    rdi = t271;

    // 0x14169cf5f: mov r15, qword ptr [rbp - 0x10]
    r15 = v11484;

    // 0x14169cf63: mov r9, r15
    r9 = v12522;

    // 0x14169cf66: mov r10, qword ptr [rbp - 8]
    r10 = v11710;

    // 0x14169cf6a: or r9, r10
    r9 = v12526;

    // 0x14169cf6d: or rax, r9
    rax = v12528;

    // 0x14169cf70: imul rax, rcx
    rax = t272;

    // 0x14169cf7e: mov r14, rax
    r14 = v12542;

    // 0x14169cf81: imul r14, rbx
    r14 = t273;

    // 0x14169cf85: add r14, rdi
    r14 = t274;

    // 0x14169cf8c: imul rdi, rcx
    rdi = t275;

    // 0x14169cf90: add rdi, qword ptr [rbp - 0x128]
    rdi = v12564;

    // 0x14169cf97: imul rax, rsi
    rax = t276;

    // 0x14169cf9b: imul rcx, rbx
    rcx = t277;

    // 0x14169cf9f: add rdi, rax
    rdi = t278;

    // 0x14169cfa2: add rcx, rax
    rcx = t279;

    // 0x14169cfa5: mov r8, qword ptr [rbp - 0x20]
    r8 = v12070;

    // 0x14169cfa9: imul rdi, r8
    rdi = v12584;

    // 0x14169cfad: add r14, rdi
    r14 = t280;

    // 0x14169cfb0: sub rcx, rdi
    rcx = t281;

    // 0x14169cfb7: add rcx, r14
    rcx = v12606;

    // 0x14169cfd0: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9438;

    // 0x14169cfd4: sub rax, rcx
    rax = t282;

    // 0x14169cfd7: mov r14, qword ptr [rbp - 0x88]
    r14 = v11450;

    // 0x14169cfde: imul rax, r14
    rax = v12653;

    // 0x14169cfec: imul rsi, rcx
    rsi = t283;

    // 0x14169cff0: sub rsi, rax
    rsi = t284;

    // 0x14169cff3: imul rsi, r9
    rsi = t285;

    // 0x14169cff7: add rsi, rax
    rsi = t286;

    // 0x14169cffa: add rcx, rsi
    rcx = t287;

    // 0x14169cffd: mov rdx, r12
    rdx = v12249;

    // 0x14169d004: or rdx, r8
    rdx = v12600;

    // 0x14169d007: neg rsi
    rsi = t288;

    // 0x14169d00a: imul rsi, rdx
    rsi = v12721;

    // 0x14169d00e: add rsi, rcx
    rsi = t289;

    // 0x14169d01f: mov rax, qword ptr [rbp - 0x130]
    rax = v9490;

    // 0x14169d026: sub rsi, rax
    rsi = t290;

    // 0x14169d029: imul rsi, r14
    rsi = v12756;

    // 0x14169d02d: mov rcx, r14
    rcx = v12661;

    // 0x14169d03a: imul r11, rax
    r11 = t291;

    // 0x14169d048: imul rdi, rax
    rdi = t292;

    // 0x14169d04c: lea r14, [rsi + rax]
    r14 = t293;

    // 0x14169d050: sub r11, rsi
    r11 = t294;

    // 0x14169d057: add rsi, r11
    rsi = v12764;

    // 0x14169d05a: add r11, r14
    r11 = v12782;

    // 0x14169d05d: sub rdi, rsi
    rdi = t295;

    // 0x14169d060: imul rdi, r10
    rdi = t296;

    // 0x14169d064: add rsi, rdi
    rsi = t297;

    // 0x14169d067: add r11, rdi
    r11 = t298;

    // 0x14169d06a: neg rsi
    rsi = t299;

    // 0x14169d06d: imul rsi, rdx
    rsi = v12840;

    // 0x14169d071: add r11, rsi
    r11 = t300;

    // 0x14169d082: mov rax, qword ptr [rbp - 0xb0]
    rax = v9555;

    // 0x14169d094: mov r14, r8
    r14 = v12600;

    // 0x14169d097: mov r8, rcx
    r8 = v12768;

    // 0x14169d09a: or r14, rcx
    r14 = v12887;

    // 0x14169d0a4: or r14, qword ptr [rbp - 0xf0]
    r14 = v12898;

    // 0x14169d0b2: or r14, r12
    r14 = v12912;

    // 0x14169d0b5: or r14, r9
    r14 = t301;

    // 0x14169d0b8: imul r14, rsi
    r14 = t302;

    // 0x14169d0ca: add r14, rsi
    r14 = t303;

    // 0x14169d0cd: mov rsi, rcx
    rsi = v12768;

    // 0x14169d0d0: mov rcx, qword ptr [rbp - 0x140]
    rcx = v9503;

    // 0x14169d0f7: add r12, rcx
    r12 = v12953;

    // 0x14169d116: add rdi, rax
    rdi = v12967;

    // 0x14169d119: mov r11, r15
    r11 = v12522;

    // 0x14169d120: sub rax, rdi
    rax = v12967;

    // 0x14169d123: add rdi, r12
    rdi = v12971;

    // 0x14169d126: add rsi, rax
    rsi = v13005;

    // 0x14169d12d: sub rax, rsi
    rax = v13005;

    // 0x14169d130: add rdi, rsi
    rdi = v13029;

    // 0x14169d137: add rdi, rax
    rdi = v13049;

    // 0x14169d149: mov r12, qword ptr [rbp - 0x148]
    r12 = v9516;

    // 0x14169d150: sub rax, r12
    rax = v13063;

    // 0x14169d173: add r12, rax
    r12 = v13077;

    // 0x14169d176: sub r15, rax
    r15 = v13083;

    // 0x14169d17d: add rax, r15
    rax = v13109;

    // 0x14169d180: sub rsi, rax
    rsi = v13089;

    // 0x14169d187: add rax, rsi
    rax = v13129;

    // 0x14169d191: add r15, r12
    r15 = v13093;

    // 0x14169d194: add r15, rsi
    r15 = v13129;

    // 0x14169d197: add r15, rax
    r15 = v13149;

    // 0x14169d19a: mov rsi, qword ptr [rbp - 0x150]
    rsi = v9529;

    // 0x14169d1a1: mov r12, qword ptr [rbp - 0x138]
    r12 = v9690;

    // 0x14169d1a8: sub r12, rsi
    r12 = t304;

    // 0x14169d1ab: mov rcx, r8
    rcx = v12889;

    // 0x14169d1ae: mov rbx, r8
    rbx = v12889;

    // 0x14169d1b1: imul rcx, r12
    rcx = v13181;

    // 0x14169d1bf: imul rax, rsi
    rax = t305;

    // 0x14169d1c3: sub rax, rcx
    rax = t306;

    // 0x14169d1c6: imul rax, r9
    rax = t307;

    // 0x14169d1ca: add rsi, rcx
    rsi = t308;

    // 0x14169d1cd: add rcx, rax
    rcx = t309;

    // 0x14169d1d0: add rax, rsi
    rax = t310;

    // 0x14169d1d3: sub r12, rcx
    r12 = t311;

    // 0x14169d1d6: imul r12, qword ptr [rbp - 0x20]
    r12 = v13239;

    // 0x14169d1db: add rcx, r12
    rcx = t312;

    // 0x14169d1de: add rax, r12
    rax = t313;

    // 0x14169d1e1: neg rcx
    rcx = t314;

    // 0x14169d1e4: mov r10, qword ptr [rbp - 0x18]
    r10 = v12249;

    // 0x14169d1ec: add rax, rcx
    rax = v13259;

    // 0x14169d1ef: mov r12, qword ptr [rbp - 0xb8]
    r12 = v9542;

    // 0x14169d1f6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v12304;

    // 0x14169d1fa: add rcx, r12
    rcx = v13289;

    // 0x14169d20a: imul rdx, r8
    rdx = v13303;

    // 0x14169d20e: mov r9, qword ptr [rbp - 0x28]
    r9 = v12319;

    // 0x14169d226: mov r9, qword ptr [rbp - 0x90]
    r9 = t315;

    // 0x14169d22d: sub r9, rdx
    r9 = t316;

    // 0x14169d230: sub r9, rsi
    r9 = v13341;

    // 0x14169d23d: add r11, r9
    r11 = t317;

    // 0x14169d246: add rcx, rsi
    rcx = v13367;

    // 0x14169d249: sub r13, rsi
    r13 = v13375;

    // 0x14169d24c: imul r11, qword ptr [rbp - 8]
    r11 = t318;

    // 0x14169d251: add rcx, r11
    rcx = t319;

    // 0x14169d254: sub r13, r11
    r13 = t320;

    // 0x14169d261: add rdx, r13
    rdx = t321;

    // 0x14169d268: add rdx, rcx
    rdx = v13403;

    // 0x14169d26b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v12476;

    // 0x14169d26f: add rsi, qword ptr [rbp - 0x70]
    rsi = t322;

    // 0x14169d273: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v9555;

    // 0x14169d27a: sub rcx, rsi
    rcx = t323;

    // 0x14169d27d: mov r8, rsi
    r8 = v13443;

    // 0x14169d28a: add rsi, rcx
    rsi = t324;

    // 0x14169d292: add rsi, r8
    rsi = v13461;

    // 0x14169d29f: sub r8, rsi
    r8 = t325;

    // 0x14169d2ac: add rcx, rsi
    rcx = t326;

    // 0x14169d2af: imul r8, rbx
    r8 = v13487;

    // 0x14169d2b3: add rcx, r8
    rcx = t327;

    // 0x14169d2bb: mov r11, r12
    r11 = v13289;

    // 0x14169d2cc: mov r10, r12
    r10 = v13289;

    // 0x14169d2cf: mov r13, r12
    r13 = v13289;

    // 0x14169d2ea: mov r12, qword ptr [rbp - 0x120]
    r12 = v10304;

    // 0x14169d2f1: mov rbx, qword ptr [rbp - 0x108]
    rbx = v10601;

    // 0x14169d30d: mov r12, qword ptr [rbp - 0xc0]
    r12 = v8663;

    // 0x14169d314: mov rbx, qword ptr [rbp - 0x30]
    rbx = v12453;

    // 0x14169d31c: mov rsi, qword ptr [rbp - 0x78]
    rsi = v12626;

    // 0x14169d325: mov rsi, qword ptr [rbp - 0x50]
    rsi = v12733;

    // 0x14169d32e: mov rsi, qword ptr [rbp - 0x48]
    rsi = v12852;

    // 0x14169d382: mov rdx, qword ptr [rbp - 0x98]
    rdx = v9568;

    // 0x14169d38c: mov rdi, qword ptr [rbp - 0x40]
    rdi = v10736;

    // 0x14169d394: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v9412;

    // 0x14169d39b: mov rcx, rsi
    rcx = v13795;

    // 0x14169d3a1: add rax, rdx
    rax = v13772;

    // 0x14169d3a4: sub rcx, rdx
    rcx = v13799;

    // 0x14169d3b4: mov r8, qword ptr [rbp - 0x88]
    r8 = v11450;

    // 0x14169d3bb: imul rdx, r8
    rdx = v13825;

    // 0x14169d3ca: mov r11, qword ptr [rbp - 0xa8]
    r11 = v9477;

    // 0x14169d3d1: mov rcx, qword ptr [rbp - 0x118]
    rcx = v10616;

    // 0x14169d3e8: mov rdx, rsi
    rdx = v13795;

    // 0x14169d3ff: add rcx, rax
    rcx = v13892;

    // 0x14169d430: add rcx, rdx
    rcx = v13935;

    // 0x14169d438: sub rdx, rcx
    rdx = v13931;

    // 0x14169d445: add rsi, rdx
    rsi = v13957;

    // 0x14169d448: imul rsi, r8
    rsi = v13959;

    // 0x14169d461: sub rdx, rdi
    rdx = v13971;

    // 0x14169d471: imul r8, qword ptr [rbp - 8]
    r8 = t328;

    // 0x14169d476: sub rdx, r8
    rdx = t329;

    // 0x14169d483: add r9, rdx
    r9 = t330;

    // 0x14169d486: imul r9, qword ptr [rbp - 0x20]
    r9 = v14025;

    // 0x14169d48b: sub rdx, r9
    rdx = t331;

    // 0x14169d498: add r10, rdx
    r10 = t332;

    // 0x14169d4a0: add rax, r11
    rax = v13858;

    // 0x14169d4a3: add rax, rcx
    rax = v14059;

    // 0x14169d4a9: add rax, rdi
    rax = v14075;

    // 0x14169d4ac: add rax, r8
    rax = t333;

    // 0x14169d4af: add rax, r9
    rax = t334;

    // 0x14169d4b2: add rax, r10
    rax = v14099;

    // 0x14169d4bf: add rcx, rax
    rcx = t335;

    // 0x14169d4c2: add rcx, rbx
    rcx = t336;

    // 0x14169d4cc: pop rbp
    rbp = v7875;

    // 0x1403b56aa: mov rsp, r12
    rsp = v13628;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13643;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13656;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7843;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8042;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8039;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13669;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12943;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7867;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8045;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v13053;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7875;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v13169;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8393;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8036;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13281;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140088fcd: mov rsi, rdx
    rsi = v14215;

    // 0x140088fd0: mov rdi, rcx
    rdi = v14159;

    // 0x140088fdd: movabs r8, 0xa991e937b476d3ed
    r8 = 0xa991e937b476d3ed;

    // 0x140088ffb: mov r9, rcx
    r9 = v14159;

    // 0x140088ffe: imul r9, rax
    r9 = t337;

    // 0x140089002: mov r15, r9
    r15 = v14355;

    // 0x140089005: shr r15, 0x20
    r15 = t338;

    // 0x140089009: mov rcx, r9
    rcx = v14355;

    // 0x14008900c: shr rcx, 0x3c
    rcx = t339;

    // 0x140089010: shr r15, cl
    r15 = t340;

    // 0x140089013: xor r15, r9
    r15 = t341;

    // 0x140089016: imul r15, rax
    r15 = t342;

    // 0x14008901a: xor r15, rdi
    r15 = t343;

    // 0x14008909c: imul rdx, r15
    rdx = t344;

    // 0x1400890a0: xor rdi, r8
    rdi = t345;

    // 0x1400890a3: xor rdi, rdx
    rdi = t346;

    // 0x1400890a6: imul r15, r14
    r15 = t347;

    // 0x1400890b1: sub rax, r15
    rax = t348;

    // 0x1400890b4: mov rcx, rdi
    rcx = v14423;

    // 0x1400890b7: mov rdx, rsi
    rdx = v14341;

    // 0x1400890be: pop rbx
    rbx = v14209;

    // 0x1400890bf: pop rbp
    rbp = v14201;

    // 0x1400890c0: pop rdi
    rdi = v14211;

    // 0x1400890c1: pop rsi
    rsi = v14179;

    // 0x1400890c2: pop r12
    r12 = v14169;

    // 0x1400890c4: pop r13
    r13 = v14193;

    // 0x1400890c6: pop r14
    r14 = v14171;

    // 0x1400890c8: pop r15
    r15 = v14195;
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t349;
    *(uint8_t*)0x7fff001fee4e = t350;
    *(uint8_t*)0x7fff001fee4d = t351;
    *(uint8_t*)0x7fff001fee4c = t352;
    *(uint8_t*)0x7fff001fee4b = t353;
    *(uint8_t*)0x7fff001fee4a = t354;
    *(uint8_t*)0x7fff001fee49 = t355;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t356;
    *(uint8_t*)0x7fff001fee76 = t357;
    *(uint8_t*)0x7fff001fee75 = t358;
    *(uint8_t*)0x7fff001fee74 = t359;
    *(uint8_t*)0x7fff001fee73 = t360;
    *(uint8_t*)0x7fff001fee72 = t361;
    *(uint8_t*)0x7fff001fee71 = t362;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t363;
    *(uint8_t*)0x7fff001fee96 = t364;
    *(uint8_t*)0x7fff001fee95 = t365;
    *(uint8_t*)0x7fff001fee94 = t366;
    *(uint8_t*)0x7fff001fee93 = t367;
    *(uint8_t*)0x7fff001fee92 = t368;
    *(uint8_t*)0x7fff001fee91 = t369;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t370;
    *(uint8_t*)0x7fff001feece = t371;
    *(uint8_t*)0x7fff001feecd = t372;
    *(uint8_t*)0x7fff001feecc = t373;
    *(uint8_t*)0x7fff001feecb = t374;
    *(uint8_t*)0x7fff001feeca = t375;
    *(uint8_t*)0x7fff001feec9 = t376;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t377;
    *(uint8_t*)0x7fff001fee26 = t378;
    *(uint8_t*)0x7fff001fee25 = t379;
    *(uint8_t*)0x7fff001fee24 = t380;
    *(uint8_t*)0x7fff001fee23 = t381;
    *(uint8_t*)0x7fff001fee22 = t382;
    *(uint8_t*)0x7fff001fee21 = t383;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t384;
    *(uint8_t*)0x7fff001fef2e = t385;
    *(uint8_t*)0x7fff001fef2d = t386;
    *(uint8_t*)0x7fff001fef2c = t387;
    *(uint8_t*)0x7fff001fef2b = t388;
    *(uint8_t*)0x7fff001fef2a = t389;
    *(uint8_t*)0x7fff001fef29 = t390;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t391;
    *(uint8_t*)0x7fff001fef3e = t392;
    *(uint8_t*)0x7fff001fef3d = t393;
    *(uint8_t*)0x7fff001fef3c = t394;
    *(uint8_t*)0x7fff001fef3b = t395;
    *(uint8_t*)0x7fff001fef3a = t396;
    *(uint8_t*)0x7fff001fef39 = t397;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t398;
    *(uint8_t*)0x7fff001fef46 = t399;
    *(uint8_t*)0x7fff001fef45 = t400;
    *(uint8_t*)0x7fff001fef44 = t401;
    *(uint8_t*)0x7fff001fef43 = t402;
    *(uint8_t*)0x7fff001fef42 = t403;
    *(uint8_t*)0x7fff001fef41 = t404;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t405;
    *(uint8_t*)0x7fff001fef66 = t406;
    *(uint8_t*)0x7fff001fef65 = t407;
    *(uint8_t*)0x7fff001fef64 = t408;
    *(uint8_t*)0x7fff001fef63 = t409;
    *(uint8_t*)0x7fff001fef62 = t410;
    *(uint8_t*)0x7fff001fef61 = t411;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t412;
    *(uint8_t*)0x7fff001fef96 = t413;
    *(uint8_t*)0x7fff001fef95 = t414;
    *(uint8_t*)0x7fff001fef94 = t415;
    *(uint8_t*)0x7fff001fef93 = t416;
    *(uint8_t*)0x7fff001fef92 = t417;
    *(uint8_t*)0x7fff001fef91 = t418;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t419;
    *(uint8_t*)0x7fff001fef9e = t420;
    *(uint8_t*)0x7fff001fef9d = t421;
    *(uint8_t*)0x7fff001fef9c = t422;
    *(uint8_t*)0x7fff001fef9b = t423;
    *(uint8_t*)0x7fff001fef9a = t424;
    *(uint8_t*)0x7fff001fef99 = t425;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t426;
    *(uint8_t*)0x7fff001fefb6 = t427;
    *(uint8_t*)0x7fff001fefb5 = t428;
    *(uint8_t*)0x7fff001fefb4 = t429;
    *(uint8_t*)0x7fff001fefb3 = t430;
    *(uint8_t*)0x7fff001fefb2 = t431;
    *(uint8_t*)0x7fff001fefb1 = t432;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140483737: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140ed9039: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140ed9047: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140ed9059: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x140ed906b: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x140ed9080: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x140cf5ed3: push rbp
    *(uint8_t*)0x7fff001fee37 = t405;
    *(uint8_t*)0x7fff001fee36 = t406;
    *(uint8_t*)0x7fff001fee35 = t407;
    *(uint8_t*)0x7fff001fee34 = t408;
    *(uint8_t*)0x7fff001fee33 = t409;
    *(uint8_t*)0x7fff001fee32 = t410;
    *(uint8_t*)0x7fff001fee31 = t411;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140cf5ee2: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v2831;

    // 0x140cf5eeb: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t433;
    *(uint8_t*)0x7fff001fedde = t434;
    *(uint8_t*)0x7fff001feddd = t435;
    *(uint8_t*)0x7fff001feddc = t436;
    *(uint8_t*)0x7fff001feddb = t437;
    *(uint8_t*)0x7fff001fedda = t438;
    *(uint8_t*)0x7fff001fedd9 = t439;
    *(uint64_t*)0x7fff001fedd8 = v2844;

    // 0x140cf5f16: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc64ea6419996a61d;

    // 0x140cf5f29: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc64ea6419996a61e;

    // 0x140cf5f40: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xea7b278b6fd55570;

    // 0x140cf5f51: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xea7b278b6fd5556f;

    // 0x140cf5f77: mov ecx, ebx
    *(bytes<0>*)<sym> = t440;

    // 0x140cf5f7f: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v2903;

    // 0x140cf5f9e: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3017;

    // 0x140cf5fa7: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t441;
    *(uint8_t*)0x7fff001fede6 = t442;
    *(uint8_t*)0x7fff001fede5 = t443;
    *(uint8_t*)0x7fff001fede4 = t444;
    *(uint8_t*)0x7fff001fede3 = t445;
    *(uint8_t*)0x7fff001fede2 = t446;
    *(uint8_t*)0x7fff001fede1 = t447;
    *(uint64_t*)0x7fff001fede0 = v3030;

    // 0x140cf5fb3: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t448;
    *(uint8_t*)0x7fff001fee06 = t449;
    *(uint8_t*)0x7fff001fee05 = t450;
    *(uint8_t*)0x7fff001fee04 = t451;
    *(uint8_t*)0x7fff001fee03 = t452;
    *(uint8_t*)0x7fff001fee02 = t453;
    *(uint8_t*)0x7fff001fee01 = t454;
    *(uint64_t*)0x7fff001fee00 = v3043;

    // 0x140cf5fc7: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v3058;

    // 0x140cf5fd6: mov qword ptr [rbp - 0x100], r11
    *(uint64_t*)0x7fff001fed30 = v3071;

    // 0x140cf5fe5: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t455;
    *(uint8_t*)0x7fff001fed1e = t456;
    *(uint8_t*)0x7fff001fed1d = t457;
    *(uint8_t*)0x7fff001fed1c = t458;
    *(uint8_t*)0x7fff001fed1b = t459;
    *(uint8_t*)0x7fff001fed1a = t460;
    *(uint8_t*)0x7fff001fed19 = t461;
    *(uint64_t*)0x7fff001fed18 = v3084;

    // 0x140cf5ff4: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = t462;
    *(uint8_t*)0x7fff001fed16 = t463;
    *(uint8_t*)0x7fff001fed15 = t464;
    *(uint8_t*)0x7fff001fed14 = t465;
    *(uint8_t*)0x7fff001fed13 = t466;
    *(uint8_t*)0x7fff001fed12 = t467;
    *(uint8_t*)0x7fff001fed11 = t468;
    *(uint64_t*)0x7fff001fed10 = v3097;

    // 0x140cf6003: mov qword ptr [rbp - 0x108], r11
    *(uint64_t*)0x7fff001fed28 = v3110;

    // 0x140cf6012: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3123;

    // 0x140cf6024: mov qword ptr [rbp - 0x110], r14
    *(uint64_t*)0x7fff001fed20 = v3138;

    // 0x140cf6043: cmp r11, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf6067: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v3217;

    // 0x140cf60a3: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3279;

    // 0x140cf60d4: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v2922;

    // 0x140cf614d: mov qword ptr [rdx + rsi], r8
    *(uint64_t*)0x7fff001ff008 = v3465;

    // 0x140cf615d: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x716250e1a5a65bc4;

    // 0x140cf6164: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v3503;

    // 0x140cf61a4: cmp r8, 0x1c
    *(bytes<0>*)<sym> = t469;

    // 0x140cf61a8: adc ecx, 0
    *(bytes<0>*)<sym> = t470;

    // 0x140cf61bd: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3615;

    // 0x140cf61cd: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x140cf620d: cmp r8w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf6218: cmp r14w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf6242: cmp di, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf624d: test r15d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf625e: cmp bx, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf626b: test r11d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cf6297: mov dword ptr [rbp - 0x70], r9d
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x140cf62c9: mov ecx, edx
    *(bytes<0>*)<sym> = t471;

    // 0x140cf62f7: mov ecx, edx
    *(bytes<0>*)<sym> = t472;

    // 0x140cf6323: mov ecx, edx
    *(bytes<0>*)<sym> = t473;

    // 0x140cf635c: mov ecx, edx
    *(bytes<0>*)<sym> = t474;

    // 0x140cf6388: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = t475;
    *(uint8_t*)0x7fff001fed46 = t476;
    *(uint8_t*)0x7fff001fed45 = t477;
    *(uint8_t*)0x7fff001fed44 = t478;
    *(uint8_t*)0x7fff001fed43 = t479;
    *(uint8_t*)0x7fff001fed42 = t480;
    *(uint8_t*)0x7fff001fed41 = t481;
    *(uint64_t*)0x7fff001fed40 = v4279;

    // 0x140cf63c9: mov ecx, edx
    *(bytes<0>*)<sym> = t482;

    // 0x140cf63e2: cmp r14, rax
    *(bytes<0>*)<sym> = t483;

    // 0x140cf63ed: and eax, r8d
    *(bytes<0>*)<sym> = t484;

    // 0x140cf63f3: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t485;
    *(uint8_t*)0x7fff001fed8e = t486;
    *(uint8_t*)0x7fff001fed8d = t487;
    *(uint8_t*)0x7fff001fed8c = t488;
    *(uint8_t*)0x7fff001fed8b = t489;
    *(uint8_t*)0x7fff001fed8a = t490;
    *(uint8_t*)0x7fff001fed89 = t491;
    *(uint64_t*)0x7fff001fed88 = v4401;

    // 0x140cf64cf: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v4660;

    // 0x140cf64ea: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v4692;

    // 0x140cf653d: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v4787;

    // 0x140cf6554: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4811;

    // 0x140cf65a7: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t492;
    *(uint8_t*)0x7fff001fee26 = t493;
    *(uint8_t*)0x7fff001fee25 = t494;
    *(uint8_t*)0x7fff001fee24 = t495;
    *(uint8_t*)0x7fff001fee23 = t496;
    *(uint8_t*)0x7fff001fee22 = t497;
    *(uint8_t*)0x7fff001fee21 = t498;
    *(uint64_t*)0x7fff001fee20 = v4923;

    // 0x140cf65ca: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v4656;

    // 0x140cf6635: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v5105;

    // 0x140cf664c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7fba038f3f3a2191;

    // 0x140cf6654: mov dword ptr [rbp - 0x74], edx
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x140cf6695: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8e087c71fa4936da;

    // 0x140cf669d: mov dword ptr [rbp - 0x78], edx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x140cf66e4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf3665e67b5a676b6;

    // 0x140cf66ec: mov dword ptr [rbp - 0x38], edx
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x140cf6767: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7f5fdf60487ecefe;

    // 0x140cf67ac: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x195b0de1be006232;

    // 0x140cf67f6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb450a3e56630dbb;

    // 0x140cf683a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5717;

    // 0x140cf6848: mov qword ptr [rbp - 0xe8], r11
    *(uint64_t*)0x7fff001fed48 = v5748;

    // 0x140cf685c: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v5118;

    // 0x140cf68a5: mov ecx, edx
    *(bytes<0>*)<sym> = t499;

    // 0x140cf68d0: mov ecx, edx
    *(bytes<0>*)<sym> = t500;

    // 0x140cf68e4: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5942;

    // 0x140cf690e: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5994;

    // 0x140cf6925: cmp rsi, rcx
    *(bytes<0>*)<sym> = t501;

    // 0x140cf692c: mov dword ptr [rbp - 0x6c], edi
    *(uint8_t*)0x7fff001fedc4 = t502;
    *(uint32_t*)0x7fff001fedc4 = t503;

    // 0x140cf6952: mov ecx, edx
    *(bytes<0>*)<sym> = t504;

    // 0x140cf696d: cmp r11, rcx
    *(bytes<0>*)<sym> = t505;

    // 0x140cf6973: mov r14d, edx
    *(bytes<0>*)<sym> = t506;

    // 0x140cf6976: mov dword ptr [rbp - 0x68], edx
    *(uint32_t*)0x7fff001fedc8 = t506;

    // 0x140cf699c: mov ecx, edx
    *(bytes<0>*)<sym> = t507;

    // 0x140cf69a8: mov r11d, edi
    *(bytes<0>*)<sym> = t503;

    // 0x140cf69c0: cmp r12, rcx
    *(bytes<0>*)<sym> = t508;

    // 0x140cf69c6: mov edi, edx
    *(bytes<0>*)<sym> = t509;

    // 0x140cf69c8: mov dword ptr [rbp - 0x64], edx
    *(uint8_t*)0x7fff001fedcc = t510;
    *(uint32_t*)0x7fff001fedcc = t509;

    // 0x140cf69eb: mov ecx, edx
    *(bytes<0>*)<sym> = t511;

    // 0x140cf69fe: mov dword ptr [rax + rcx], edx
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x140cf6a0b: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t512;
    *(uint8_t*)0x7fff001fede6 = t513;
    *(uint8_t*)0x7fff001fede5 = t514;
    *(uint8_t*)0x7fff001fede4 = t515;
    *(uint8_t*)0x7fff001fede3 = t516;
    *(uint8_t*)0x7fff001fede2 = t517;
    *(uint8_t*)0x7fff001fede1 = t518;
    *(uint64_t*)0x7fff001fede0 = v6312;

    // 0x140cf6a55: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6402;

    // 0x140cf6a5f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t519;
    *(uint8_t*)0x7fff001fedee = t520;
    *(uint8_t*)0x7fff001feded = t521;
    *(uint8_t*)0x7fff001fedec = t522;
    *(uint8_t*)0x7fff001fedeb = t523;
    *(uint8_t*)0x7fff001fedea = t524;
    *(uint8_t*)0x7fff001fede9 = t525;
    *(uint64_t*)0x7fff001fede8 = v6426;

    // 0x140cf6ad2: mov r11d, r14d
    *(bytes<0>*)<sym> = t526;

    // 0x140cf6af1: mov qword ptr [r13], rbx
    *(uint8_t*)0x7fff001fee47 = t527;
    *(uint8_t*)0x7fff001fee46 = t528;
    *(uint8_t*)0x7fff001fee45 = t529;
    *(uint8_t*)0x7fff001fee44 = t530;
    *(uint8_t*)0x7fff001fee43 = t531;
    *(uint8_t*)0x7fff001fee42 = t532;
    *(uint8_t*)0x7fff001fee41 = t533;
    *(uint64_t*)0x7fff001fee40 = v6434;

    // 0x140cf6af5: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t534;
    *(uint8_t*)0x7fff001fee4e = t535;
    *(uint8_t*)0x7fff001fee4d = t536;
    *(uint8_t*)0x7fff001fee4c = t537;
    *(uint8_t*)0x7fff001fee4b = t538;
    *(uint8_t*)0x7fff001fee4a = t539;
    *(uint8_t*)0x7fff001fee49 = t540;
    *(uint64_t*)0x7fff001fee48 = v6571;

    // 0x140cf6b1f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6652;

    // 0x140cf6b38: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6685;

    // 0x140cf6b5a: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6734;

    // 0x140cf6b74: mov qword ptr [r13 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t541;
    *(uint8_t*)0x7fff001feece = t542;
    *(uint8_t*)0x7fff001feecd = t543;
    *(uint8_t*)0x7fff001feecc = t544;
    *(uint8_t*)0x7fff001feecb = t545;
    *(uint8_t*)0x7fff001feeca = t546;
    *(uint8_t*)0x7fff001feec9 = t547;
    *(uint64_t*)0x7fff001feec8 = v6778;

    // 0x140cf6b7b: mov eax, r14d
    *(bytes<0>*)<sym> = t526;

    // 0x140cf6bdd: mov qword ptr [r13 + 0xf0], rbx
    *(uint64_t*)0x7fff001fef30 = v6903;

    // 0x140cf6c0d: mov qword ptr [r13 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t548;
    *(uint8_t*)0x7fff001fef9e = t549;
    *(uint8_t*)0x7fff001fef9d = t550;
    *(uint8_t*)0x7fff001fef9c = t551;
    *(uint8_t*)0x7fff001fef9b = t552;
    *(uint8_t*)0x7fff001fef9a = t553;
    *(uint8_t*)0x7fff001fef99 = t554;
    *(uint64_t*)0x7fff001fef98 = v6960;

    // 0x140cf6c4d: mov qword ptr [r13 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t555;
    *(uint8_t*)0x7fff001fefb6 = t556;
    *(uint8_t*)0x7fff001fefb5 = t557;
    *(uint8_t*)0x7fff001fefb4 = t558;
    *(uint8_t*)0x7fff001fefb3 = t559;
    *(uint8_t*)0x7fff001fefb2 = t560;
    *(uint8_t*)0x7fff001fefb1 = t561;
    *(uint64_t*)0x7fff001fefb0 = v7055;

    // 0x140cf6cbb: sub ebx, r8d
    *(bytes<0>*)<sym> = t562;

    // 0x140cf6cc1: add ebx, r8d
    *(bytes<0>*)<sym> = t563;

    // 0x140cf6cd1: sub r14d, ebx
    *(bytes<0>*)<sym> = t564;

    // 0x140cf6cea: sub ebx, r14d
    *(bytes<0>*)<sym> = t565;

    // 0x140cf6cf7: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v7260;

    // 0x140cf6d02: mov r10d, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t506;

    // 0x140cf6d09: mov eax, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t503;

    // 0x140cf6d0c: and r14d, eax
    *(bytes<0>*)<sym> = t566;

    // 0x140cf6d0f: mov edx, dword ptr [rbp - 0x64]
    *(bytes<0>*)<sym> = t509;

    // 0x140cf6d23: sub r9d, ebx
    *(bytes<0>*)<sym> = t567;

    // 0x140cf6d34: mov word ptr [rbx + 0x198], r9w
    *(uint8_t*)0x7fff001fefd9 = t568;
    *(uint16_t*)0x7fff001fefd8 = t569;

    // 0x140cf6da3: mov dword ptr [rbx + 0x19a], eax
    *(uint8_t*)0x7fff001fefdd = t570;
    *(uint8_t*)0x7fff001fefdc = t571;
    *(uint8_t*)0x7fff001fefdb = t572;
    *(uint8_t*)0x7fff001fefda = t573;
    *(uint32_t*)0x7fff001fefda = t574;

    // 0x140cf6dad: mov word ptr [rbx + 0x19e], ax
    *(uint8_t*)0x7fff001fefdf = t575;
    *(uint8_t*)0x7fff001fefde = t576;
    *(uint16_t*)0x7fff001fefde = t577;

    // 0x140cf6dc9: lea esi, [rax - 0x4e75]
    *(bytes<0>*)<sym> = t578;

    // 0x140cf6dd9: mov word ptr [rbx + 0x1a0], si
    *(uint16_t*)0x7fff001fefe0 = 0x4e75;

    // 0x140cf6e02: mov dword ptr [rbx + 0x1a2], eax
    *(uint32_t*)0x7fff001fefe2 = 0x2566061b;

    // 0x140cf6e0c: mov word ptr [rbx + 0x1a6], ax
    *(uint16_t*)0x7fff001fefe6 = 0xea04;

    // 0x140cf6e27: mov word ptr [rbx + 0x1a8], 0x42e3
    *(uint16_t*)0x7fff001fefe8 = 0x42e3;

    // 0x140cf6e30: mov qword ptr [rbx + 0x1aa], rax
    *(uint64_t*)0x7fff001fefea = v7635;

    // 0x1401b0ddb: push r15
    *(uint8_t*)0x7fff001feff7 = t579;
    *(uint8_t*)0x7fff001feff6 = t580;
    *(uint8_t*)0x7fff001feff5 = t581;
    *(uint8_t*)0x7fff001feff4 = t582;
    *(uint8_t*)0x7fff001feff3 = t583;
    *(uint8_t*)0x7fff001feff2 = t584;
    *(uint8_t*)0x7fff001feff1 = t585;
    *(uint64_t*)0x7fff001feff0 = v7869;

    // 0x1401b0ddd: push r14
    *(uint8_t*)0x7fff001fefef = t586;
    *(uint8_t*)0x7fff001fefee = t587;
    *(uint8_t*)0x7fff001fefed = t588;
    *(uint8_t*)0x7fff001fefec = t589;
    *(uint8_t*)0x7fff001fefeb = t590;
    *(uint8_t*)0x7fff001fefe9 = t591;
    *(uint64_t*)0x7fff001fefe8 = v7845;

    // 0x1401b0ddf: push rsi
    *(uint8_t*)0x7fff001fefe7 = t592;
    *(uint8_t*)0x7fff001fefe6 = t593;
    *(uint8_t*)0x7fff001fefe5 = t594;
    *(uint8_t*)0x7fff001fefe4 = t595;
    *(uint8_t*)0x7fff001fefe3 = t596;
    *(uint8_t*)0x7fff001fefe2 = t597;
    *(uint8_t*)0x7fff001fefe1 = t598;
    *(uint64_t*)0x7fff001fefe0 = v7853;

    // 0x1401b0de0: push rdi
    *(uint8_t*)0x7fff001fefdf = t599;
    *(uint8_t*)0x7fff001fefde = t600;
    *(uint8_t*)0x7fff001fefdd = t601;
    *(uint8_t*)0x7fff001fefdc = t602;
    *(uint8_t*)0x7fff001fefdb = t603;
    *(uint8_t*)0x7fff001fefda = t604;
    *(uint8_t*)0x7fff001fefd9 = t605;
    *(uint64_t*)0x7fff001fefd8 = v7885;

    // 0x1401b0de1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t606;
    *(uint8_t*)0x7fff001fefd6 = t607;
    *(uint8_t*)0x7fff001fefd5 = t608;
    *(uint8_t*)0x7fff001fefd4 = t609;
    *(uint8_t*)0x7fff001fefd3 = t610;
    *(uint8_t*)0x7fff001fefd2 = t611;
    *(uint8_t*)0x7fff001fefd1 = t612;
    *(uint64_t*)0x7fff001fefd0 = v7883;

    // 0x1401b0e0e: test rdx, rdx
    *(bytes<0>*)<sym> = v7889;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t613;
    *(uint8_t*)0x7fff001fee4e = t614;
    *(uint8_t*)0x7fff001fee4d = t615;
    *(uint8_t*)0x7fff001fee4c = t616;
    *(uint8_t*)0x7fff001fee4b = t617;
    *(uint8_t*)0x7fff001fee4a = t618;
    *(uint8_t*)0x7fff001fee49 = t619;
    *(uint64_t*)0x7fff001fee48 = v8000;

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
    *(uint8_t*)0x7fff001fee77 = t620;
    *(uint8_t*)0x7fff001fee76 = t621;
    *(uint8_t*)0x7fff001fee75 = t622;
    *(uint8_t*)0x7fff001fee74 = t623;
    *(uint8_t*)0x7fff001fee73 = t624;
    *(uint8_t*)0x7fff001fee72 = t625;
    *(uint8_t*)0x7fff001fee71 = t626;
    *(uint64_t*)0x7fff001fee70 = v7985;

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
    *(uint64_t*)0x7fff001fee88 = v7843;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t627;
    *(uint8_t*)0x7fff001fee96 = t628;
    *(uint8_t*)0x7fff001fee95 = t629;
    *(uint8_t*)0x7fff001fee94 = t630;
    *(uint8_t*)0x7fff001fee93 = t631;
    *(uint8_t*)0x7fff001fee92 = t632;
    *(uint8_t*)0x7fff001fee91 = t633;
    *(uint64_t*)0x7fff001fee90 = v8042;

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
    *(uint8_t*)0x7fff001feecf = t634;
    *(uint8_t*)0x7fff001feece = t635;
    *(uint8_t*)0x7fff001feecd = t636;
    *(uint8_t*)0x7fff001feecc = t637;
    *(uint8_t*)0x7fff001feecb = t638;
    *(uint8_t*)0x7fff001feeca = t639;
    *(uint8_t*)0x7fff001feec9 = t640;
    *(uint64_t*)0x7fff001feec8 = v8039;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v7981;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v8257;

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
    *(uint64_t*)0x7fff001fee30 = v8271;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8305;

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
    *(uint64_t*)0x7fff001fee28 = v8318;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t641;
    *(uint8_t*)0x7fff001fee26 = t642;
    *(uint8_t*)0x7fff001fee25 = t643;
    *(uint8_t*)0x7fff001fee24 = t644;
    *(uint8_t*)0x7fff001fee23 = t645;
    *(uint8_t*)0x7fff001fee22 = t646;
    *(uint8_t*)0x7fff001fee21 = t647;
    *(uint64_t*)0x7fff001fee20 = v8033;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v8380;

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
    *(uint8_t*)0x7fff001fef2f = t648;
    *(uint8_t*)0x7fff001fef2e = t649;
    *(uint8_t*)0x7fff001fef2d = t650;
    *(uint8_t*)0x7fff001fef2c = t651;
    *(uint8_t*)0x7fff001fef2b = t652;
    *(uint8_t*)0x7fff001fef2a = t653;
    *(uint8_t*)0x7fff001fef29 = t654;
    *(uint64_t*)0x7fff001fef28 = v7863;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v8396;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t655;
    *(uint8_t*)0x7fff001fef3e = t656;
    *(uint8_t*)0x7fff001fef3d = t657;
    *(uint8_t*)0x7fff001fef3c = t658;
    *(uint8_t*)0x7fff001fef3b = t659;
    *(uint8_t*)0x7fff001fef3a = t660;
    *(uint8_t*)0x7fff001fef39 = t661;
    *(uint64_t*)0x7fff001fef38 = v7867;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t662;
    *(uint8_t*)0x7fff001fef46 = t663;
    *(uint8_t*)0x7fff001fef45 = t664;
    *(uint8_t*)0x7fff001fef44 = t665;
    *(uint8_t*)0x7fff001fef43 = t666;
    *(uint8_t*)0x7fff001fef42 = t667;
    *(uint8_t*)0x7fff001fef41 = t668;
    *(uint64_t*)0x7fff001fef40 = v8045;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = v7871;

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
    *(uint8_t*)0x7fff001fef67 = t669;
    *(uint8_t*)0x7fff001fef66 = t670;
    *(uint8_t*)0x7fff001fef65 = t671;
    *(uint8_t*)0x7fff001fef64 = t672;
    *(uint8_t*)0x7fff001fef63 = t673;
    *(uint8_t*)0x7fff001fef62 = t674;
    *(uint8_t*)0x7fff001fef61 = t675;
    *(uint64_t*)0x7fff001fef60 = v7875;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = v7877;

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
    *(uint8_t*)0x7fff001fef97 = t676;
    *(uint8_t*)0x7fff001fef96 = t677;
    *(uint8_t*)0x7fff001fef95 = t678;
    *(uint8_t*)0x7fff001fef94 = t679;
    *(uint8_t*)0x7fff001fef93 = t680;
    *(uint8_t*)0x7fff001fef92 = t681;
    *(uint8_t*)0x7fff001fef91 = t682;
    *(uint64_t*)0x7fff001fef90 = v8393;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t683;
    *(uint8_t*)0x7fff001fef9e = t684;
    *(uint8_t*)0x7fff001fef9d = t685;
    *(uint8_t*)0x7fff001fef9c = t686;
    *(uint8_t*)0x7fff001fef9b = t687;
    *(uint8_t*)0x7fff001fef9a = t688;
    *(uint8_t*)0x7fff001fef99 = t689;
    *(uint64_t*)0x7fff001fef98 = v8036;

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
    *(uint8_t*)0x7fff001fefb7 = t690;
    *(uint8_t*)0x7fff001fefb6 = t691;
    *(uint8_t*)0x7fff001fefb5 = t692;
    *(uint8_t*)0x7fff001fefb4 = t693;
    *(uint8_t*)0x7fff001fefb3 = t694;
    *(uint8_t*)0x7fff001fefb2 = t695;
    *(uint8_t*)0x7fff001fefb1 = t696;
    *(uint64_t*)0x7fff001fefb0 = v7889;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14048d659: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8667;

    // 0x142161650: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8700;

    // 0x14216165e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8719;

    // 0x142161670: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v8732;

    // 0x142161682: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v8745;

    // 0x142161697: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v8760;

    // 0x14169c33b: push rbp
    *(uint8_t*)0x7fff001fee37 = t669;
    *(uint8_t*)0x7fff001fee36 = t670;
    *(uint8_t*)0x7fff001fee35 = t671;
    *(uint8_t*)0x7fff001fee34 = t672;
    *(uint8_t*)0x7fff001fee33 = t673;
    *(uint8_t*)0x7fff001fee32 = t674;
    *(uint8_t*)0x7fff001fee31 = t675;
    *(uint64_t*)0x7fff001fee30 = v7875;

    // 0x14169c362: cmp r9, rax
    *(bytes<0>*)<sym> = 0x89be432032819acd;

    // 0x14169c368: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v8842;

    // 0x14169c378: cmp r9, rax
    *(bytes<0>*)<sym> = 0x89be432032819ace;

    // 0x14169c37e: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v8872;

    // 0x14169c38a: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t697;
    *(uint8_t*)0x7fff001fedc6 = t698;
    *(uint8_t*)0x7fff001fedc5 = t699;
    *(uint8_t*)0x7fff001fedc4 = t700;
    *(uint8_t*)0x7fff001fedc3 = t701;
    *(uint8_t*)0x7fff001fedc2 = t702;
    *(uint8_t*)0x7fff001fedc1 = t703;
    *(uint64_t*)0x7fff001fedc0 = v8885;

    // 0x14169c3a8: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t704;
    *(uint8_t*)0x7fff001fee26 = t705;
    *(uint8_t*)0x7fff001fee25 = t706;
    *(uint8_t*)0x7fff001fee24 = t707;
    *(uint8_t*)0x7fff001fee23 = t708;
    *(uint8_t*)0x7fff001fee22 = t709;
    *(uint8_t*)0x7fff001fee21 = t710;
    *(uint64_t*)0x7fff001fee20 = v8911;

    // 0x14169c3da: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v8663;

    // 0x14169c442: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0xff;
    *(uint8_t*)0x7fff001fecde = 0x51;
    *(uint8_t*)0x7fff001fecdd = 0xaf;
    *(uint8_t*)0x7fff001fecdc = 0xd7;
    *(uint8_t*)0x7fff001fecdb = 0xed;
    *(uint8_t*)0x7fff001fecda = 0x55;
    *(uint8_t*)0x7fff001fecd9 = 0x8c;
    *(uint64_t*)0x7fff001fecd8 = v8821;

    // 0x14169c4d1: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6289287965ccf5dd;

    // 0x14169c515: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x18736b08411a1cf4;

    // 0x14169c553: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x8f;
    *(uint8_t*)0x7fff001fed96 = 0x34;
    *(uint8_t*)0x7fff001fed95 = 0x9c;
    *(uint8_t*)0x7fff001fed94 = 0xd2;
    *(uint8_t*)0x7fff001fed93 = 0xe1;
    *(uint8_t*)0x7fff001fed92 = 0x64;
    *(uint8_t*)0x7fff001fed91 = 0x2e;
    *(uint64_t*)0x7fff001fed90 = v9412;

    // 0x14169c55e: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t711;
    *(uint8_t*)0x7fff001fedbe = t712;
    *(uint8_t*)0x7fff001fedbd = t713;
    *(uint8_t*)0x7fff001fedbc = t714;
    *(uint8_t*)0x7fff001fedbb = t715;
    *(uint8_t*)0x7fff001fedba = t716;
    *(uint8_t*)0x7fff001fedb9 = t717;
    *(uint64_t*)0x7fff001fedb8 = v9425;

    // 0x14169c566: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t718;
    *(uint8_t*)0x7fff001fedee = t719;
    *(uint8_t*)0x7fff001feded = t720;
    *(uint8_t*)0x7fff001fedec = t721;
    *(uint8_t*)0x7fff001fedeb = t722;
    *(uint8_t*)0x7fff001fedea = t723;
    *(uint8_t*)0x7fff001fede9 = t724;
    *(uint64_t*)0x7fff001fede8 = v9438;

    // 0x14169c56e: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v9451;

    // 0x14169c579: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v9464;

    // 0x14169c584: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v9477;

    // 0x14169c592: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t725;
    *(uint8_t*)0x7fff001fed06 = t726;
    *(uint8_t*)0x7fff001fed05 = t727;
    *(uint8_t*)0x7fff001fed04 = t728;
    *(uint8_t*)0x7fff001fed03 = t729;
    *(uint8_t*)0x7fff001fed02 = t730;
    *(uint8_t*)0x7fff001fed01 = t731;
    *(uint64_t*)0x7fff001fed00 = v9490;

    // 0x14169c5a0: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v9503;

    // 0x14169c5ae: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v9516;

    // 0x14169c5bc: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t732;
    *(uint8_t*)0x7fff001fece6 = t733;
    *(uint8_t*)0x7fff001fece5 = t734;
    *(uint8_t*)0x7fff001fece4 = t735;
    *(uint8_t*)0x7fff001fece3 = t736;
    *(uint8_t*)0x7fff001fece2 = t737;
    *(uint8_t*)0x7fff001fece1 = t738;
    *(uint64_t*)0x7fff001fece0 = v9529;

    // 0x14169c5ca: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x77;
    *(uint8_t*)0x7fff001fed7e = 0x12;
    *(uint8_t*)0x7fff001fed7d = 0x95;
    *(uint8_t*)0x7fff001fed7c = 0xba;
    *(uint8_t*)0x7fff001fed7b = 0x51;
    *(uint8_t*)0x7fff001fed7a = 0x58;
    *(uint8_t*)0x7fff001fed79 = 0x39;
    *(uint64_t*)0x7fff001fed78 = v9542;

    // 0x14169c5d8: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x94;
    *(uint8_t*)0x7fff001fed86 = 0x28;
    *(uint8_t*)0x7fff001fed85 = 0x26;
    *(uint8_t*)0x7fff001fed84 = 0x75;
    *(uint8_t*)0x7fff001fed83 = 0x45;
    *(uint8_t*)0x7fff001fed82 = 0x4b;
    *(uint8_t*)0x7fff001fed81 = 0xcf;
    *(uint64_t*)0x7fff001fed80 = v9555;

    // 0x14169c5e6: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xe6;
    *(uint8_t*)0x7fff001fed9e = 0x9b;
    *(uint8_t*)0x7fff001fed9d = 0xdc;
    *(uint8_t*)0x7fff001fed9c = 0x6e;
    *(uint8_t*)0x7fff001fed9b = 0xca;
    *(uint8_t*)0x7fff001fed9a = 0xbb;
    *(uint8_t*)0x7fff001fed99 = 0xcf;
    *(uint64_t*)0x7fff001fed98 = v9568;

    // 0x14169c5f1: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v9581;

    // 0x14169c635: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v9408;

    // 0x14169c641: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v9690;

    // 0x14169c660: cmp rdx, 0xa
    *(bytes<0>*)<sym> = 0x0;

    // 0x14169c688: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v9793;

    // 0x14169c710: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9815;

    // 0x14169c7b3: cmp r13, rax
    *(bytes<0>*)<sym> = 0xaabaaae327f8ca4;

    // 0x14169c7c4: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v10155;

    // 0x14169c7ee: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t739;
    *(uint8_t*)0x7fff001fedce = t740;
    *(uint8_t*)0x7fff001fedcd = t741;
    *(uint8_t*)0x7fff001fedcc = t742;
    *(uint8_t*)0x7fff001fedcb = t743;
    *(uint8_t*)0x7fff001fedca = t744;
    *(uint8_t*)0x7fff001fedc9 = t745;
    *(uint64_t*)0x7fff001fedc8 = v10225;

    // 0x14169c83d: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x8;
    *(uint8_t*)0x7fff001fed11 = 0x8f;
    *(uint64_t*)0x7fff001fed10 = v10304;

    // 0x14169c868: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0xf6;
    *(uint8_t*)0x7fff001fedb6 = 0x39;
    *(uint8_t*)0x7fff001fedb5 = 0xf6;
    *(uint8_t*)0x7fff001fedb4 = 0x6f;
    *(uint8_t*)0x7fff001fedb3 = 0x62;
    *(uint8_t*)0x7fff001fedb2 = 0xaa;
    *(uint8_t*)0x7fff001fedb1 = 0x2a;
    *(uint64_t*)0x7fff001fedb0 = v10292;

    // 0x14169c938: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x2;
    *(uint64_t*)0x7fff001fed28 = v10601;

    // 0x14169c942: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x90;
    *(uint8_t*)0x7fff001fed1e = 0x17;
    *(uint8_t*)0x7fff001fed1d = 0x38;
    *(uint8_t*)0x7fff001fed1c = 0x6e;
    *(uint8_t*)0x7fff001fed1b = 0xd4;
    *(uint8_t*)0x7fff001fed1a = 0x46;
    *(uint8_t*)0x7fff001fed19 = 0x54;
    *(uint64_t*)0x7fff001fed18 = v10616;

    // 0x14169c99a: cmp r10, rax
    *(bytes<0>*)<sym> = 0x6d1043969de628bd;

    // 0x14169c9aa: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10736;

    // 0x14169ca2c: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v10895;

    // 0x14169ca77: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v10986;

    // 0x14169cac4: cmp r9, rax
    *(bytes<0>*)<sym> = 0x27ddb013e4942ce6;

    // 0x14169caca: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v11094;

    // 0x14169cade: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11111;

    // 0x14169cb14: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v11186;

    // 0x14169cb6d: mov ecx, edx
    *(bytes<0>*)<sym> = t746;

    // 0x14169cb9d: mov ecx, edx
    *(bytes<0>*)<sym> = t747;

    // 0x14169cbdd: mov ecx, edx
    *(bytes<0>*)<sym> = t748;

    // 0x14169cc03: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11450;

    // 0x14169cc22: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11484;

    // 0x14169cc2a: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0xd6;
    *(uint8_t*)0x7fff001fed4e = 0xd5;
    *(uint8_t*)0x7fff001fed4d = 0x4e;
    *(uint8_t*)0x7fff001fed4c = 0x9b;
    *(uint8_t*)0x7fff001fed4b = 0xe;
    *(uint8_t*)0x7fff001fed4a = 0x8b;
    *(uint8_t*)0x7fff001fed49 = 0xf4;
    *(uint64_t*)0x7fff001fed48 = v11478;

    // 0x14169cc31: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v11228;

    // 0x14169cc42: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0xd6;
    *(uint8_t*)0x7fff001fed66 = 0xd5;
    *(uint8_t*)0x7fff001fed65 = 0x4e;
    *(uint8_t*)0x7fff001fed64 = 0x9b;
    *(uint8_t*)0x7fff001fed63 = 0xe;
    *(uint8_t*)0x7fff001fed62 = 0x8b;
    *(uint8_t*)0x7fff001fed61 = 0xf4;
    *(uint64_t*)0x7fff001fed60 = v11502;

    // 0x14169cc4d: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v11547;

    // 0x14169cc7b: mov ecx, edx
    *(bytes<0>*)<sym> = t749;

    // 0x14169cc99: cmp r15, rax
    *(bytes<0>*)<sym> = t750;

    // 0x14169cca2: movzx eax, r8b
    *(bytes<0>*)<sym> = t751;
    *(bytes<0>*)<sym> = t752;

    // 0x14169ccc7: mov ecx, edx
    *(bytes<0>*)<sym> = t753;

    // 0x14169cccc: and esi, eax
    *(bytes<0>*)<sym> = t754;

    // 0x14169ccce: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t755;
    *(uint8_t*)0x7fff001fee2e = t756;
    *(uint8_t*)0x7fff001fee2d = t757;
    *(uint8_t*)0x7fff001fee2c = t758;
    *(uint8_t*)0x7fff001fee2b = t759;
    *(uint8_t*)0x7fff001fee2a = t760;
    *(uint8_t*)0x7fff001fee29 = t761;
    *(uint64_t*)0x7fff001fee28 = v11710;

    // 0x14169ccdc: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t762;
    *(uint8_t*)0x7fff001feda6 = t763;
    *(uint8_t*)0x7fff001feda5 = t764;
    *(uint8_t*)0x7fff001feda4 = t765;
    *(uint8_t*)0x7fff001feda3 = t766;
    *(uint8_t*)0x7fff001feda2 = t767;
    *(uint8_t*)0x7fff001feda1 = t768;
    *(uint64_t*)0x7fff001feda0 = v11739;

    // 0x14169cd3b: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t769;
    *(uint8_t*)0x7fff001fed5e = t770;
    *(uint8_t*)0x7fff001fed5d = t771;
    *(uint8_t*)0x7fff001fed5c = t772;
    *(uint8_t*)0x7fff001fed5b = t773;
    *(uint8_t*)0x7fff001fed5a = t774;
    *(uint8_t*)0x7fff001fed59 = t775;
    *(uint64_t*)0x7fff001fed58 = v11860;

    // 0x14169cd46: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t776;
    *(uint8_t*)0x7fff001fed56 = t777;
    *(uint8_t*)0x7fff001fed55 = t778;
    *(uint8_t*)0x7fff001fed54 = t779;
    *(uint8_t*)0x7fff001fed53 = t780;
    *(uint8_t*)0x7fff001fed52 = t781;
    *(uint8_t*)0x7fff001fed51 = t782;
    *(uint64_t*)0x7fff001fed50 = v11875;

    // 0x14169cdf1: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12070;

    // 0x14169ce42: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc0147ac25675b47d;

    // 0x14169ce56: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v12186;

    // 0x14169cec1: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v12304;

    // 0x14169cec8: add qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t783;
    *(uint8_t*)0x7fff001feda6 = t784;
    *(uint8_t*)0x7fff001feda5 = t785;
    *(uint8_t*)0x7fff001feda4 = t786;
    *(uint8_t*)0x7fff001feda3 = t787;
    *(uint8_t*)0x7fff001feda2 = t788;
    *(uint8_t*)0x7fff001feda1 = t789;
    *(uint64_t*)0x7fff001feda0 = t315;

    // 0x14169cecf: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x18;
    *(uint8_t*)0x7fff001fee0e = 0x22;
    *(uint8_t*)0x7fff001fee0d = 0x7;
    *(uint8_t*)0x7fff001fee0c = 0x18;
    *(uint8_t*)0x7fff001fee0b = 0x90;
    *(uint8_t*)0x7fff001fee0a = 0xb;
    *(uint8_t*)0x7fff001fee09 = 0xf5;
    *(uint64_t*)0x7fff001fee08 = v12319;

    // 0x14169cf24: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t790;
    *(uint8_t*)0x7fff001fee06 = t791;
    *(uint8_t*)0x7fff001fee05 = t792;
    *(uint8_t*)0x7fff001fee04 = t793;
    *(uint8_t*)0x7fff001fee03 = t794;
    *(uint8_t*)0x7fff001fee02 = t795;
    *(uint8_t*)0x7fff001fee01 = t796;
    *(uint64_t*)0x7fff001fee00 = v12453;

    // 0x14169cf39: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xb7;
    *(uint8_t*)0x7fff001fedde = 0x76;
    *(uint8_t*)0x7fff001feddd = 0xbe;
    *(uint8_t*)0x7fff001feddc = 0xd1;
    *(uint8_t*)0x7fff001feddb = 0x1c;
    *(uint8_t*)0x7fff001fedda = 0xd7;
    *(uint8_t*)0x7fff001fedd9 = 0x7f;
    *(uint64_t*)0x7fff001fedd8 = v12476;

    // 0x14169cfba: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t797;
    *(uint8_t*)0x7fff001fedbe = t798;
    *(uint8_t*)0x7fff001fedbd = t799;
    *(uint8_t*)0x7fff001fedbc = t800;
    *(uint8_t*)0x7fff001fedbb = t801;
    *(uint8_t*)0x7fff001fedba = t802;
    *(uint8_t*)0x7fff001fedb9 = t803;
    *(uint64_t*)0x7fff001fedb8 = v12626;

    // 0x14169d000: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12249;

    // 0x14169d011: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t804;
    *(uint8_t*)0x7fff001fede6 = t805;
    *(uint8_t*)0x7fff001fede5 = t806;
    *(uint8_t*)0x7fff001fede4 = t807;
    *(uint8_t*)0x7fff001fede3 = t808;
    *(uint8_t*)0x7fff001fede2 = t809;
    *(uint8_t*)0x7fff001fede1 = t810;
    *(uint64_t*)0x7fff001fede0 = v12733;

    // 0x14169d074: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t811;
    *(uint8_t*)0x7fff001fedee = t812;
    *(uint8_t*)0x7fff001feded = t813;
    *(uint8_t*)0x7fff001fedec = t814;
    *(uint8_t*)0x7fff001fedeb = t815;
    *(uint8_t*)0x7fff001fedea = t816;
    *(uint8_t*)0x7fff001fede9 = t817;
    *(uint64_t*)0x7fff001fede8 = v12852;

    // 0x14169d2dc: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x28;

    // 0x14169d2f8: mov qword ptr [rbx + r9], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0x8f;
    *(uint64_t*)0x7fff001ff008 = v13577;

    // 0x14169d30a: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14169d318: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t818;
    *(uint8_t*)0x7fff001fee46 = t819;
    *(uint8_t*)0x7fff001fee45 = t820;
    *(uint8_t*)0x7fff001fee44 = t821;
    *(uint8_t*)0x7fff001fee43 = t822;
    *(uint8_t*)0x7fff001fee42 = t823;
    *(uint8_t*)0x7fff001fee41 = t824;
    *(uint64_t*)0x7fff001fee40 = v13630;

    // 0x14169d320: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t825;
    *(uint8_t*)0x7fff001fee4e = t826;
    *(uint8_t*)0x7fff001fee4d = t827;
    *(uint8_t*)0x7fff001fee4c = t828;
    *(uint8_t*)0x7fff001fee4b = t829;
    *(uint8_t*)0x7fff001fee4a = t830;
    *(uint8_t*)0x7fff001fee49 = t831;
    *(uint64_t*)0x7fff001fee48 = v13643;

    // 0x14169d329: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t832;
    *(uint8_t*)0x7fff001fee76 = t833;
    *(uint8_t*)0x7fff001fee75 = t834;
    *(uint8_t*)0x7fff001fee74 = t835;
    *(uint8_t*)0x7fff001fee73 = t836;
    *(uint8_t*)0x7fff001fee72 = t837;
    *(uint8_t*)0x7fff001fee71 = t838;
    *(uint64_t*)0x7fff001fee70 = v13656;

    // 0x14169d332: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t839;
    *(uint8_t*)0x7fff001fef2e = t840;
    *(uint8_t*)0x7fff001fef2d = t841;
    *(uint8_t*)0x7fff001fef2c = t842;
    *(uint8_t*)0x7fff001fef2b = t843;
    *(uint8_t*)0x7fff001fef2a = t844;
    *(uint8_t*)0x7fff001fef29 = t845;
    *(uint64_t*)0x7fff001fef28 = v13669;

    // 0x14169d33a: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t846;
    *(uint8_t*)0x7fff001fef36 = t847;
    *(uint8_t*)0x7fff001fef35 = t848;
    *(uint8_t*)0x7fff001fef34 = t849;
    *(uint8_t*)0x7fff001fef33 = t850;
    *(uint8_t*)0x7fff001fef32 = t851;
    *(uint8_t*)0x7fff001fef31 = t852;
    *(uint64_t*)0x7fff001fef30 = v12943;

    // 0x14169d342: mov qword ptr [r12 + 0x108], rdi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v13053;

    // 0x14169d34a: mov qword ptr [r12 + 0x128], r15
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v13169;

    // 0x14169d352: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t853;
    *(uint8_t*)0x7fff001fefb6 = t854;
    *(uint8_t*)0x7fff001fefb5 = t855;
    *(uint8_t*)0x7fff001fefb4 = t856;
    *(uint8_t*)0x7fff001fefb3 = t857;
    *(uint8_t*)0x7fff001fefb2 = t858;
    *(uint8_t*)0x7fff001fefb1 = t859;
    *(uint64_t*)0x7fff001fefb0 = v13281;

    // 0x14169d35a: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t860;
    *(uint8_t*)0x7fff001fefde = t861;
    *(uint8_t*)0x7fff001fefdd = t862;
    *(uint8_t*)0x7fff001fefdc = t863;
    *(uint8_t*)0x7fff001fefdb = t864;
    *(uint8_t*)0x7fff001fefda = t865;
    *(uint8_t*)0x7fff001fefd9 = t866;
    *(uint64_t*)0x7fff001fefd8 = v13433;

    // 0x14169d362: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t867;
    *(uint8_t*)0x7fff001fefe6 = t868;
    *(uint8_t*)0x7fff001fefe5 = t869;
    *(uint8_t*)0x7fff001fefe4 = t870;
    *(uint8_t*)0x7fff001fefe3 = t871;
    *(uint8_t*)0x7fff001fefe2 = t872;
    *(uint8_t*)0x7fff001fefe1 = t873;
    *(uint64_t*)0x7fff001fefe0 = v13509;

    // 0x14169d3c2: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v13839;

    // 0x14169d402: mov qword ptr [r12 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v13904;

    // 0x1403b56ad: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x56;
    *(uint64_t*)0x7fff001fee38 = 0x1403b56b2;

    // 0x1403b56ba: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x56;
    *(uint64_t*)0x7fff001feff8 = 0x1403b56be;

    // 0x140088fbd: push r15
    *(uint8_t*)0x7fff001feff7 = t874;
    *(uint8_t*)0x7fff001feff6 = t875;
    *(uint8_t*)0x7fff001feff5 = t876;
    *(uint8_t*)0x7fff001feff4 = t877;
    *(uint8_t*)0x7fff001feff3 = t878;
    *(uint8_t*)0x7fff001feff2 = t879;
    *(uint8_t*)0x7fff001feff1 = t880;
    *(uint64_t*)0x7fff001feff0 = v14195;

    // 0x140088fbf: push r14
    *(uint8_t*)0x7fff001fefef = t881;
    *(uint8_t*)0x7fff001fefee = t882;
    *(uint8_t*)0x7fff001fefed = t883;
    *(uint8_t*)0x7fff001fefec = t884;
    *(uint8_t*)0x7fff001fefeb = t885;
    *(uint8_t*)0x7fff001fefe9 = t886;
    *(uint64_t*)0x7fff001fefe8 = v14171;

    // 0x140088fc1: push r13
    *(uint8_t*)0x7fff001fefe7 = t887;
    *(uint8_t*)0x7fff001fefe6 = t888;
    *(uint8_t*)0x7fff001fefe5 = t889;
    *(uint8_t*)0x7fff001fefe4 = t890;
    *(uint8_t*)0x7fff001fefe3 = t891;
    *(uint8_t*)0x7fff001fefe2 = t892;
    *(uint8_t*)0x7fff001fefe1 = t893;
    *(uint64_t*)0x7fff001fefe0 = v14193;

    // 0x140088fc3: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v14169;

    // 0x140088fc5: push rsi
    *(uint8_t*)0x7fff001fefd7 = t894;
    *(uint8_t*)0x7fff001fefd6 = t895;
    *(uint8_t*)0x7fff001fefd5 = t896;
    *(uint8_t*)0x7fff001fefd4 = t897;
    *(uint8_t*)0x7fff001fefd3 = t898;
    *(uint8_t*)0x7fff001fefd2 = t899;
    *(uint8_t*)0x7fff001fefd1 = t900;
    *(uint64_t*)0x7fff001fefd0 = v14179;

    // 0x140088fc6: push rdi
    *(uint8_t*)0x7fff001fefcf = t901;
    *(uint8_t*)0x7fff001fefce = t902;
    *(uint8_t*)0x7fff001fefcd = t903;
    *(uint8_t*)0x7fff001fefcc = t904;
    *(uint8_t*)0x7fff001fefcb = t905;
    *(uint8_t*)0x7fff001fefca = t906;
    *(uint8_t*)0x7fff001fefc9 = t907;
    *(uint64_t*)0x7fff001fefc8 = v14211;

    // 0x140088fc7: push rbp
    *(uint8_t*)0x7fff001fefc7 = t908;
    *(uint8_t*)0x7fff001fefc6 = t909;
    *(uint8_t*)0x7fff001fefc5 = t910;
    *(uint8_t*)0x7fff001fefc4 = t911;
    *(uint8_t*)0x7fff001fefc3 = t912;
    *(uint8_t*)0x7fff001fefc2 = t913;
    *(uint8_t*)0x7fff001fefc1 = t914;
    *(uint64_t*)0x7fff001fefc0 = v14201;

    // 0x140088fc8: push rbx
    *(uint8_t*)0x7fff001fefbf = t915;
    *(uint8_t*)0x7fff001fefbe = t916;
    *(uint8_t*)0x7fff001fefbd = t917;
    *(uint8_t*)0x7fff001fefbc = t918;
    *(uint8_t*)0x7fff001fefbb = t919;
    *(uint8_t*)0x7fff001fefba = t920;
    *(uint8_t*)0x7fff001fefb9 = t921;
    *(uint64_t*)0x7fff001fefb8 = v14209;

    // 0x14008901f: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0xc3e20ee417b3dda7: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t922;
    *(uint8_t*)0xc3e20ee417b3dda7 = t922;

    // 0xc3e20ee417b3dda9: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t923;
    *(uint8_t*)0xc3e20ee417b3dda7 = t923;

    // 0xc3e20ee417b3ddab: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t924;
    *(uint8_t*)0xc3e20ee417b3dda7 = t924;

    // 0xc3e20ee417b3ddad: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t925;
    *(uint8_t*)0xc3e20ee417b3dda7 = t925;

    // 0xc3e20ee417b3ddaf: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t926;
    *(uint8_t*)0xc3e20ee417b3dda7 = t926;

    // 0xc3e20ee417b3ddb1: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t927;
    *(uint8_t*)0xc3e20ee417b3dda7 = t927;

    // 0xc3e20ee417b3ddb3: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t928;
    *(uint8_t*)0xc3e20ee417b3dda7 = t928;

    // 0xc3e20ee417b3ddb5: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t929;
    *(uint8_t*)0xc3e20ee417b3dda7 = t929;

    // 0xc3e20ee417b3ddb7: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t930;
    *(uint8_t*)0xc3e20ee417b3dda7 = t930;

    // 0xc3e20ee417b3ddb9: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t931;
    *(uint8_t*)0xc3e20ee417b3dda7 = t931;

    // 0xc3e20ee417b3ddbb: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t932;
    *(uint8_t*)0xc3e20ee417b3dda7 = t932;

    // 0xc3e20ee417b3ddbd: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t933;
    *(uint8_t*)0xc3e20ee417b3dda7 = t933;

    // 0xc3e20ee417b3ddbf: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t934;
    *(uint8_t*)0xc3e20ee417b3dda7 = t934;

    // 0xc3e20ee417b3ddc1: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t935;
    *(uint8_t*)0xc3e20ee417b3dda7 = t935;

    // 0xc3e20ee417b3ddc3: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t936;
    *(uint8_t*)0xc3e20ee417b3dda7 = t936;

    // 0xc3e20ee417b3ddc5: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t937;
    *(uint8_t*)0xc3e20ee417b3dda7 = t937;

    // 0xc3e20ee417b3ddc7: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t938;
    *(uint8_t*)0xc3e20ee417b3dda7 = t938;

    // 0xc3e20ee417b3ddc9: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t939;
    *(uint8_t*)0xc3e20ee417b3dda7 = t939;

    // 0xc3e20ee417b3ddcb: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t940;
    *(uint8_t*)0xc3e20ee417b3dda7 = t940;

    // 0xc3e20ee417b3ddcd: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t941;
    *(uint8_t*)0xc3e20ee417b3dda7 = t941;

    // 0xc3e20ee417b3ddcf: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t942;
    *(uint8_t*)0xc3e20ee417b3dda7 = t942;

    // 0xc3e20ee417b3ddd1: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t943;
    *(uint8_t*)0xc3e20ee417b3dda7 = t943;

    // 0xc3e20ee417b3ddd3: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t944;
    *(uint8_t*)0xc3e20ee417b3dda7 = t944;

    // 0xc3e20ee417b3ddd5: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t945;
    *(uint8_t*)0xc3e20ee417b3dda7 = t945;

    // 0xc3e20ee417b3ddd7: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t946;
    *(uint8_t*)0xc3e20ee417b3dda7 = t946;

    // 0xc3e20ee417b3ddd9: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t947;
    *(uint8_t*)0xc3e20ee417b3dda7 = t947;

    // 0xc3e20ee417b3dddb: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t948;
    *(uint8_t*)0xc3e20ee417b3dda7 = t948;

    // 0xc3e20ee417b3dddd: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t949;
    *(uint8_t*)0xc3e20ee417b3dda7 = t949;

    // 0xc3e20ee417b3dddf: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t950;
    *(uint8_t*)0xc3e20ee417b3dda7 = t950;

    // 0xc3e20ee417b3dde1: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t951;
    *(uint8_t*)0xc3e20ee417b3dda7 = t951;

    // 0xc3e20ee417b3dde3: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t952;
    *(uint8_t*)0xc3e20ee417b3dda7 = t952;

    // 0xc3e20ee417b3dde5: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t953;
    *(uint8_t*)0xc3e20ee417b3dda7 = t953;

    // 0xc3e20ee417b3dde7: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t954;
    *(uint8_t*)0xc3e20ee417b3dda7 = t954;

    // 0xc3e20ee417b3dde9: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t955;
    *(uint8_t*)0xc3e20ee417b3dda7 = t955;

    // 0xc3e20ee417b3ddeb: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t956;
    *(uint8_t*)0xc3e20ee417b3dda7 = t956;

    // 0xc3e20ee417b3dded: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t957;
    *(uint8_t*)0xc3e20ee417b3dda7 = t957;

    // 0xc3e20ee417b3ddef: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t958;
    *(uint8_t*)0xc3e20ee417b3dda7 = t958;

    // 0xc3e20ee417b3ddf1: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t959;
    *(uint8_t*)0xc3e20ee417b3dda7 = t959;

    // 0xc3e20ee417b3ddf3: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t960;
    *(uint8_t*)0xc3e20ee417b3dda7 = t960;

    // 0xc3e20ee417b3ddf5: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t961;
    *(uint8_t*)0xc3e20ee417b3dda7 = t961;

    // 0xc3e20ee417b3ddf7: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t962;
    *(uint8_t*)0xc3e20ee417b3dda7 = t962;
```
